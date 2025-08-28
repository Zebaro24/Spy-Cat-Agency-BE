from mongoengine import Document, StringField, IntField, ReferenceField

from app.schemas.spy_cat import SpyCatResponse


class SpyCat(Document):
    name = StringField(required=True)
    years_of_experience = IntField(required=True, min_value=0)
    breed = StringField(required=True)
    salary = IntField(required=True, min_value=0)
    current_mission = ReferenceField("Mission", required=False)

    def to_pydantic(self):
        return SpyCatResponse(
            id=str(self.id),
            name=self.name,
            breed=self.breed,
            years_of_experience=self.years_of_experience,
            salary=self.salary,
            current_mission=str(self.current_mission.id) if self.current_mission else None
        )
