import re
from datetime import datetime

from .base_validator import BaseValidator


GST_PATTERN = re.compile(
    r"^\d{2}[A-Z]{5}\d{4}[A-Z][A-Z0-9]Z[A-Z0-9]$"
)

PAN_PATTERN = re.compile(
    r"^[A-Z]{5}\d{4}[A-Z]$"
)


class GSTCertificateValidator(BaseValidator):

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

            "legal_name",
            "trade_name",
            "constitution_of_business",
            "address",
            "state",
            "jurisdiction",
            "issuing_authority",

        ]:

            data[field] = self.clean_text(
                data.get(field)
            )

        if data.get("gstin"):

            data["gstin"] = (

                data["gstin"]

                .replace(" ", "")

                .upper()

            )

            if not GST_PATTERN.match(
                data["gstin"]
            ):

                data["gstin"] = None

        if data.get("pan"):

            data["pan"] = (

                data["pan"]

                .replace(" ", "")

                .upper()

            )

            if not PAN_PATTERN.match(
                data["pan"]
            ):

                data["pan"] = None

        if not self._valid_date(
            data.get("registration_date")
        ):

            data["registration_date"] = None

        if not self._valid_date(
            data.get("effective_date")
        ):

            data["effective_date"] = None

        return data