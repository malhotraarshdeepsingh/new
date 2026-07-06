import re

from .base_validator import BaseValidator


IFSC_PATTERN = re.compile(
    r"^[A-Z]{4}0[A-Z0-9]{6}$"
)

MICR_PATTERN = re.compile(
    r"^\d{9}$"
)


class CancelledChequeValidator(BaseValidator):

    def validate(self, data):

        data = self.clone(data)

        for field in [

            "account_holder_name",
            "bank_name",
            "branch_name",
            "account_number",
            "cheque_number",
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

        if data.get("micr"):

            data["micr"] = (
                data["micr"]
                .replace(" ", "")
            )

            if not MICR_PATTERN.match(
                data["micr"]
            ):

                data["micr"] = None

        return data