from typing import Optional

from pydantic import BaseModel, ConfigDict


class VoterIDSchema(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    voter_id: Optional[str] = None

    name: Optional[str] = None

    father_name: Optional[str] = None

    gender: Optional[str] = None

    date_of_birth: Optional[str] = None

    address: Optional[str] = None