from typing import Optional

from pydantic import BaseModel, ConfigDict


class DrivingLicenceSchema(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    licence_number: Optional[str] = None

    name: Optional[str] = None

    father_name: Optional[str] = None

    date_of_birth: Optional[str] = None

    issue_date: Optional[str] = None

    expiry_date: Optional[str] = None

    valid_from: Optional[str] = None

    valid_till: Optional[str] = None

    address: Optional[str] = None

    blood_group: Optional[str] = None

    vehicle_classes: Optional[str] = None