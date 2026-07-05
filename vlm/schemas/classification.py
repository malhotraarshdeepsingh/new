from pydantic import BaseModel, ConfigDict


class ClassificationSchema(BaseModel):

    model_config = ConfigDict(
        extra="forbid"
    )

    document_type: str

    confidence: float

    reason: str