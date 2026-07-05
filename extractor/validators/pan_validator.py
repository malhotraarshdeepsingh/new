import re

from .base_validator import BaseValidator


PAN_PATTERN = re.compile(
    r"^[A-Z]{5}[0-9]{4}[A-Z]$"
)


class PANValidator(BaseValidator):

    def validate(self, data):

        data = self.clone(data)

        # ----------------------------
        # Name
        # ----------------------------

        data["name"] = self.remove_extra_spaces(
            data.get("name")
        )

        data["father_name"] = self.remove_extra_spaces(
            data.get("father_name")
        )

        # ----------------------------
        # DOB
        # ----------------------------

        data["date_of_birth"] = self.clean_string(
            data.get("date_of_birth")
        )

        # ----------------------------
        # PAN
        # ----------------------------

        pan = self.upper(
            data.get("pan_number")
        )

        if pan:

            pan = pan.replace(" ", "")

        if not pan or not PAN_PATTERN.match(pan):

            pan = None

        data["pan_number"] = pan

        return data