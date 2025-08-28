from mongoengine import (
    Document,
    EmbeddedDocument,
    StringField,
    BooleanField,
    ListField,
    EmbeddedDocumentField,
    ReferenceField
)
from app.models.spy_cat import SpyCat
from app.schemas.mission import MissionResponse, TargetSchema


class Target(EmbeddedDocument):
    name = StringField(required=True)
    country = StringField(required=True)
    notes = StringField(default="")
    complete = BooleanField(default=False)

class Mission(Document):
    cat = ReferenceField(SpyCat, required=False)
    targets = ListField(EmbeddedDocumentField(Target), required=True)
    complete = BooleanField(default=False)

    def to_pydantic(self):
        return MissionResponse(
            id=str(self.id),
            cat=str(self.cat.id) if self.cat else None,
            targets=[TargetSchema(
                name=t.name,
                country=t.country,
                notes=t.notes,
                complete=t.complete
            ) for t in self.targets],
            complete=self.complete
        )
