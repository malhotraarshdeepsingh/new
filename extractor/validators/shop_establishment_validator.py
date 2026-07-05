from datetime import datetime

from .base_validator import BaseValidator


class ShopEstablishmentValidator(BaseValidator):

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

            "establishment_name",
            "owner_name",
            "license_number",
            "registration_number",
            "business_type",
            "address",
            "issuing_authority",
            "state",
            "district",

        ]:

            data[field] = self.clean_text(
                data.get(field)
            )

        if not self._valid_date(
            data.get("issue_date")
        ):

            data["issue_date"] = None

        if not self._valid_date(
            data.get("expiry_date")
        ):

            data["expiry_date"] = None

        return data