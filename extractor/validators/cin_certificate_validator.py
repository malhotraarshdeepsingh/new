import re
from datetime import datetime

from .base_validator import BaseValidator


CIN_PATTERN = re.compile(
    r"^[A-Z]\d{5}[A-Z]{2}\d{4}[A-Z]{3}\d{6}$"
)


class CINCertificateValidator(BaseValidator):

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

            "company_name",
            "company_type",
            "company_category",
            "company_subcategory",
            "roc",
            "registered_office",
            "state",
            "issuing_authority",

        ]:

            data[field] = self.clean_text(
                data.get(field)
            )

        if data.get("cin"):

            data["cin"] = (

                data["cin"]

                .replace(" ", "")

                .upper()

            )

            if not CIN_PATTERN.match(
                data["cin"]
            ):

                data["cin"] = None

        if not self._valid_date(
            data.get("date_of_incorporation")
        ):

            data["date_of_incorporation"] = None

        return data