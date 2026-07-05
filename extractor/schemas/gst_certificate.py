from typing import Optional

from pydantic import BaseModel


class GSTCertificateSchema(BaseModel):

    legal_name: Optional[str] = None

    trade_name: Optional[str] = None

    gstin: Optional[str] = None

    pan: Optional[str] = None

    constitution_of_business: Optional[str] = None

    registration_date: Optional[str] = None

    effective_date: Optional[str] = None

    address: Optional[str] = None

    state: Optional[str] = None

    jurisdiction: Optional[str] = None

    issuing_authority: Optional[str] = None