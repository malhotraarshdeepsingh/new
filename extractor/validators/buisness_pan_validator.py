import re
from datetime import datetime

from .base_validator import BaseValidator


PAN_PATTERN = re.compile(
    r"^[A-Z]{5}\d{4}[A-Z]$"
)


class BusinessPANValidator(BaseValidator):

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

            "entity_name",
            "entity_type",
            "issuing_authority",

        ]:

            data[field] = self.clean_text(
                data.get(field)
            )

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
            data.get("date_of_incorporation")
        ):

            data["date_of_incorporation"] = None

        return data