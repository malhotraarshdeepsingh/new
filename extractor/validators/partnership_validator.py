from datetime import datetime

from .base_validator import BaseValidator


class PartnershipValidator(BaseValidator):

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

            "firm_name",
            "partnership_type",
            "registered_address",
            "business_nature",
            "duration",
            "registration_number",

        ]:

            data[field] = self.clean_text(
                data.get(field)
            )

        if data.get("partners"):

            data["partners"] = [

                self.clean_text(name)

                for name in data["partners"]

                if name

            ]

        if data.get("authorized_signatories"):

            data["authorized_signatories"] = [

                self.clean_text(name)

                for name in data["authorized_signatories"]

                if name

            ]

        if not self._valid_date(
            data.get("date_of_execution")
        ):

            data["date_of_execution"] = None

        if not self._valid_date(
            data.get("effective_date")
        ):

            data["effective_date"] = None

        return data