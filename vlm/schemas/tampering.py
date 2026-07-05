from pydantic import BaseModel


class TamperingSchema(BaseModel):

    tampered: bool

    confidence: float

    reason: str