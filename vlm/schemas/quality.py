from pydantic import BaseModel


class QualitySchema(BaseModel):

    blur: bool

    glare: bool

    cropped: bool

    rotated: bool

    complete_document: bool

    confidence: float