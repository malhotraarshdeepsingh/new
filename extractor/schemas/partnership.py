from typing import Optional

from pydantic import BaseModel


class PartnershipSchema(BaseModel):

    firm_name: Optional[str] = None

    partnership_type: Optional[str] = None

    partners: list[str] = []

    registered_address: Optional[str] = None

    business_nature: Optional[str] = None

    date_of_execution: Optional[str] = None

    effective_date: Optional[str] = None

    duration: Optional[str] = None

    authorized_signatories: list[str] = []

    registration_number: Optional[str] = None