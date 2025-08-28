from bson import ObjectId
from fastapi import APIRouter, HTTPException
from app.models.mission import Mission
from app.models.spy_cat import SpyCat
from app.schemas.mission import MissionCreate, MissionUpdate, MissionResponse

router = APIRouter(prefix="/missions", tags=["Missions"])


@router.get("/", response_model=list[MissionResponse])
def list_missions():
    missions = Mission.objects()
    return [m.to_pydantic() for m in missions]


@router.get("/{mission_id}", response_model=MissionResponse)
def get_mission(mission_id: str):
    if not ObjectId.is_valid(mission_id):
        raise HTTPException(status_code=400, detail="Invalid Mission ID")
    mission = Mission.objects(id=mission_id).first()
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")
    return mission.to_pydantic()


@router.post("/", response_model=MissionResponse)
def create_mission(mission_data: MissionCreate):
    if mission_data.cat:
        if not ObjectId.is_valid(mission_data.cat):
            raise HTTPException(status_code=400, detail="Invalid Cat ID")
        cat = SpyCat.objects(id=mission_data.cat).first()
        if not cat:
            raise HTTPException(status_code=404, detail="Cat not found")
        if cat.current_mission:
            raise HTTPException(status_code=400, detail="Cat is already on a mission")
    if not 1 <= len(mission_data.targets) <= 3:
        raise HTTPException(status_code=400, detail="Targets must be 1-3")

    mission = Mission(**mission_data.model_dump()).save()

    if mission_data.cat:
        cat.update(current_mission=mission)

    return mission.to_pydantic()


@router.patch("/{mission_id}", response_model=MissionResponse)
def update_mission(mission_id: str, mission_data: MissionUpdate):
    if not ObjectId.is_valid(mission_id):
        raise HTTPException(status_code=400, detail="Invalid Mission ID")
    mission = Mission.objects(id=mission_id).first()
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")

    if mission_data.cat:
        if not ObjectId.is_valid(mission_data.cat):
            raise HTTPException(status_code=400, detail="Invalid Cat ID")
        cat = SpyCat.objects(id=mission_data.cat).first()
        if not cat:
            raise HTTPException(status_code=404, detail="Cat not found")
        if cat.current_mission and cat.current_mission.id != mission.id:
            raise HTTPException(status_code=400, detail="Cat is already on another mission")

        if mission.cat and mission.cat.id != cat.id:
            mission.cat.update(current_mission=None)
        cat.update(current_mission=mission)

    mission.update(**mission_data.model_dump())
    return Mission.objects(id=mission_id).first().to_pydantic()


@router.delete("/{mission_id}")
def delete_mission(mission_id: str):
    if not ObjectId.is_valid(mission_id):
        raise HTTPException(status_code=400, detail="Invalid Mission ID")
    mission = Mission.objects(id=mission_id).first()
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")
    if mission.cat:
        raise HTTPException(status_code=400, detail="Mission already assigned to a cat")
    mission.delete()
    return {"detail": "Mission deleted"}
