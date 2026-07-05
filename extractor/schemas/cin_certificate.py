from typing import Optional

from pydantic import BaseModel


class CINCertificateSchema(BaseModel):

    company_name: Optional[str] = None

    cin: Optional[str] = None

    company_type: Optional[str] = None

    company_category: Optional[str] = None

    company_subcategory: Optional[str] = None

    date_of_incorporation: Optional[str] = None

    roc: Optional[str] = None

    registered_office: Optional[str] = None

    state: Optional[str] = None

    issuing_authority: Optional[str] = None