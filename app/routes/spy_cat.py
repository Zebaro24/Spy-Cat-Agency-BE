from bson import ObjectId
from fastapi import APIRouter, HTTPException
from app.models.spy_cat import SpyCat
from app.schemas.spy_cat import SpyCatCreate, SpyCatUpdate, SpyCatResponse
from app.services.cat_validation import validate_breed

router = APIRouter(prefix="/cats", tags=["Spy Cats"])

@router.get("/", response_model=list[SpyCatResponse])
def list_cats():
    spy_cats = SpyCat.objects()
    return [c.to_pydantic() for c in spy_cats]

@router.get("/{cat_id}", response_model=SpyCatResponse)
def get_cat(cat_id: str):
    if not ObjectId.is_valid(cat_id):
        raise HTTPException(status_code=400, detail="Invalid Cat ID")
    cat = SpyCat.objects(id=cat_id).first()
    if not cat:
        raise HTTPException(status_code=404, detail="Cat not found")
    return cat.to_pydantic()

@router.post("/", response_model=SpyCatResponse)
def create_cat(cat_data: SpyCatCreate):
    if not validate_breed(cat_data.breed):
        raise HTTPException(status_code=400, detail="Invalid breed")
    cat = SpyCat(**cat_data.model_dump()).save()
    return cat.to_pydantic()

@router.patch("/{cat_id}", response_model=SpyCatResponse)
def update_cat(cat_id: str, cat_data: SpyCatUpdate):
    if not ObjectId.is_valid(cat_id):
        raise HTTPException(status_code=400, detail="Invalid Cat ID")
    cat = SpyCat.objects(id=cat_id).first()
    if not cat:
        raise HTTPException(status_code=404, detail="Cat not found")
    cat.update(**cat_data.model_dump())
    return SpyCat.objects(id=cat_id).first().to_pydantic()

@router.delete("/{cat_id}")
def delete_cat(cat_id: str):
    if not ObjectId.is_valid(cat_id):
        raise HTTPException(status_code=400, detail="Invalid Cat ID")
    cat = SpyCat.objects(id=cat_id).first()
    if not cat:
        raise HTTPException(status_code=404, detail="Cat not found")
    cat.delete()
    return {"detail": "Cat deleted"}
