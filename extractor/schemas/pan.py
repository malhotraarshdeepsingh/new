from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class PanSchema(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    name: Optional[str] = Field(
        default=None,
        description="Full name of PAN holder"
    )

    father_name: Optional[str] = Field(
        default=None,
        description="Father's full name"
    )

    date_of_birth: Optional[str] = Field(
        default=None,
        description="Date of birth exactly as printed"
    )

    pan_number: Optional[str] = Field(
        default=None,
        description="10-character PAN Number"
    )