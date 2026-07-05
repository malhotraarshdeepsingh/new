from typing import Optional

from pydantic import BaseModel


class ShopEstablishmentSchema(BaseModel):

    establishment_name: Optional[str] = None

    owner_name: Optional[str] = None

    license_number: Optional[str] = None

    registration_number: Optional[str] = None

    business_type: Optional[str] = None

    address: Optional[str] = None

    issue_date: Optional[str] = None

    expiry_date: Optional[str] = None

    issuing_authority: Optional[str] = None

    state: Optional[str] = None

    district: Optional[str] = None