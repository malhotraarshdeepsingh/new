from pydantic import BaseModel

from .enums import DecisionStatus


class DecisionResponse(BaseModel):

    status: DecisionStatus

    confidence: float

    missing_documents: list[str] = []

    warnings: list[str] = []

    recommendations: list[str] = []

    cross_document_results: dict = {}