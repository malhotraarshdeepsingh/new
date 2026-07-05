from typing import Optional
from pydantic import BaseModel


class BankStatementSchema(BaseModel):

    account_holder_name: Optional[str] = None

    address: Optional[str] = None

    bank_name: Optional[str] = None

    branch_name: Optional[str] = None

    account_number: Optional[str] = None

    ifsc: Optional[str] = None

    statement_date: Optional[str] = None

    statement_period: Optional[str] = None

    customer_id: Optional[str] = None

    account_type: Optional[str] = None