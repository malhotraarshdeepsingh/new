import re
from datetime import datetime

from .base_validator import BaseValidator


IFSC_PATTERN = re.compile(
    r"^[A-Z]{4}0[A-Z0-9]{6}$"
)

MICR_PATTERN = re.compile(
    r"^\d{9}$"
)


class PassbookValidator(BaseValidator):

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
            "father_name",
            "address",
            "bank_name",
            "branch_name",
            "account_number",
            "customer_id",
            "account_type",

        ]:

            data[field] = self.clean_string(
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
            data.get("date_of_opening")
        ):

            data["date_of_opening"] = None

        return data