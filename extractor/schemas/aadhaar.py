from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

class AadhaarSchema(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    name: Optional[str] = Field(default=None)

    aadhaar_number: Optional[str] = Field(default=None)

    date_of_birth: Optional[str] = Field(default=None)

    gender: Optional[str] = Field(default=None)

    address: Optional[str] = Field(default=None)