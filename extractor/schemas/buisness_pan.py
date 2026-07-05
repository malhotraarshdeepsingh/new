from typing import Optional

from pydantic import BaseModel


class BusinessPANSchema(BaseModel):

    entity_name: Optional[str] = None

    pan: Optional[str] = None

    entity_type: Optional[str] = None

    date_of_incorporation: Optional[str] = None

    issuing_authority: Optional[str] = None