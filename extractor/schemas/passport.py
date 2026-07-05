from typing import Optional

from pydantic import BaseModel, ConfigDict


class PassportSchema(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    passport_number: Optional[str] = None

    surname: Optional[str] = None

    given_names: Optional[str] = None

    nationality: Optional[str] = None

    date_of_birth: Optional[str] = None

    gender: Optional[str] = None

    place_of_birth: Optional[str] = None

    place_of_issue: Optional[str] = None

    date_of_issue: Optional[str] = None

    date_of_expiry: Optional[str] = None

    father_name: Optional[str] = None

    mother_name: Optional[str] = None

    spouse_name: Optional[str] = None

    address: Optional[str] = None