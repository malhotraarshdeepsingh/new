from typing import Optional

from pydantic import BaseModel


class CancelledChequeSchema(BaseModel):

    account_holder_name: Optional[str] = None

    bank_name: Optional[str] = None

    branch_name: Optional[str] = None

    account_number: Optional[str] = None

    ifsc: Optional[str] = None

    micr: Optional[str] = None

    cheque_number: Optional[str] = None

    account_type: Optional[str] = None