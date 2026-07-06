from typing import Any

from pydantic import BaseModel, Field

from .enums import DecisionStatus


class Issue(BaseModel):

    code: str

    message: str

    severity: str = "warning"


class Recommendation(BaseModel):

    action: str

    message: str

    documents: list[str] = Field(default_factory=list)


class CrossDocumentMatch(BaseModel):

    document_1: str

    document_2: str

    score: float

    matched_fields: dict[str, float] = Field(
        default_factory=dict
    )


class DecisionResponse(BaseModel):

    status: DecisionStatus

    workflow: str

    confidence: float

    verified_documents: list[str] = Field(
        default_factory=list
    )

    missing_documents: list[str] = Field(
        default_factory=list
    )

    issues: list[Issue] = Field(
        default_factory=list
    )

    warnings: list[str] = Field(
        default_factory=list
    )

    recommendations: list[Recommendation] = Field(
        default_factory=list
    )

    cross_matches: list[CrossDocumentMatch] = Field(
        default_factory=list
    )

    metadata: dict[str, Any] = Field(
        default_factory=dict
    )