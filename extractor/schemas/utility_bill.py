from typing import Optional

from pydantic import BaseModel


class UtilityBillSchema(BaseModel):

    name: Optional[str] = None

    address: Optional[str] = None

    issuer: Optional[str] = None

    consumer_number: Optional[str] = None

    account_number: Optional[str] = None

    bill_number: Optional[str] = None

    bill_date: Optional[str] = None

    due_date: Optional[str] = None

    billing_period: Optional[str] = None

    amount_due: Optional[str] = None

    connection_type: Optional[str] = None