from pydantic import BaseModel, Field
from typing import List, Optional

from app.schemas.spy_cat import SpyCatResponse


class TargetSchema(BaseModel):
    name: str
    country: str
    notes: Optional[str] = ""
    complete: Optional[bool] = False


class MissionCreate(BaseModel):
    cat: Optional[str]
    targets: List[TargetSchema]
    complete: Optional[bool] = False


class MissionUpdate(BaseModel):
    cat: Optional[str]
    targets: Optional[List[TargetSchema]]
    complete: Optional[bool]


class MissionResponse(BaseModel):
    id: str
    cat: Optional[str]
    targets: List[TargetSchema]
    complete: bool

    class Config:
        from_attributes = True
