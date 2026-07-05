import re
from datetime import datetime

from .base_validator import BaseValidator


IFSC_PATTERN = re.compile(
    r"^[A-Z]{4}0[A-Z0-9]{6}$"
)

MICR_PATTERN = re.compile(
    r"^\d{9}$"
)


class CancelledChequeValidator(BaseValidator):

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
            "bank_name",
            "branch_name",
            "account_number",
            "cheque_number",
            "statement_period",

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

        if data.get("micr"):

            data["micr"] = (
                data["micr"]
                .replace(" ", "")
            )

            if not MICR_PATTERN.match(
                data["micr"]
            ):

                data["micr"] = None

        if not self._valid_date(
            data.get("statement_date")
        ):

            data["statement_date"] = None

        for field in [

            "opening_balance",
            "closing_balance",

        ]:

            value = data.get(field)

            if value:

                data[field] = (

                    value

                    .replace("₹", "")

                    .replace(",", "")

                    .strip()

                )

        return data