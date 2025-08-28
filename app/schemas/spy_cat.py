from pydantic import BaseModel, PositiveInt


class SpyCatCreate(BaseModel):
    name: str
    years_of_experience: PositiveInt
    breed: str
    salary: PositiveInt


class SpyCatUpdate(BaseModel):
    salary: PositiveInt


class SpyCatResponse(BaseModel):
    id: str
    name: str
    years_of_experience: int
    breed: str
    salary: int
    current_mission: str | None

    class Config:
        from_attributes = True
