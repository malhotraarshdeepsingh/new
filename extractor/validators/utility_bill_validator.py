from datetime import datetime

from .base_validator import BaseValidator


class UtilityBillValidator(BaseValidator):

    def _valid_date(
        self,
        value,
    ):

        if value is None:
            return False

        formats = [

            "%d/%m/%Y",
            "%d-%m-%Y",
            "%d.%m.%Y",

            "%d/%m/%y",
            "%d-%m-%y",

            "%Y-%m-%d",
        ]

        for fmt in formats:

            try:

                datetime.strptime(
                    value,
                    fmt,
                )

                return True

            except ValueError:

                pass

        return False

    def validate(
        self,
        data,
    ):

        data = self.clone(data)

        for field in [

            "name",
            "address",
            "issuer",
            "consumer_number",
            "account_number",
            "bill_number",
            "billing_period",
            "connection_type",

        ]:

            data[field] = self.clean_text(
                data.get(field)
            )

        if not self._valid_date(
            data.get("bill_date")
        ):

            data["bill_date"] = None

        if not self._valid_date(
            data.get("due_date")
        ):

            data["due_date"] = None

        amount = data.get(
            "amount_due"
        )

        if amount:

            amount = (
                amount
                .replace("₹", "")
                .replace(",", "")
                .strip()
            )

            data["amount_due"] = amount

        return data