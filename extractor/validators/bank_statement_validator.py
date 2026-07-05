import re
from datetime import datetime

from .base_validator import BaseValidator


IFSC_PATTERN = re.compile(
    r"^[A-Z]{4}0[A-Z0-9]{6}$"
)


class BankStatementValidator(BaseValidator):

    def _valid_date(self, value):

        if value is None:
            return False

        formats = [

            "%d/%m/%Y",
            "%d-%m-%Y",
            "%d.%m.%Y",
            "%Y-%m-%d",

        ]

        for fmt in formats:

            try:

                datetime.strptime(value, fmt)
                return True

            except ValueError:

                pass

        return False

    def validate(self, data):

        data = self.clone(data)

        for field in [

            "account_holder_name",
            "address",
            "bank_name",
            "branch_name",
            "account_number",
            "statement_period",
            "customer_id",
            "account_type",

        ]:

            data[field] = self.clean_text(
                data.get(field)
            )

        if data.get("ifsc"):

            data["ifsc"] = (
                data["ifsc"]
                .replace(" ", "")
                .upper()
            )

            if not IFSC_PATTERN.match(
                data["ifsc"]
            ):

                data["ifsc"] = None

        if not self._valid_date(
            data.get("statement_date")
        ):

            data["statement_date"] = None

        return data