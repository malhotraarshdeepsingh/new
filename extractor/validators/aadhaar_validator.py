import re

from .base_validator import BaseValidator


AADHAAR_PATTERN = re.compile(
    r"^\d{4}\s?\d{4}\s?\d{4}$"
)

AADHAAR_PATTERN2 = re.compile(
    r"^\d{12}$"
)


class AadhaarValidator(BaseValidator):

    def validate(self, data):

        data = self.clone(data)

        data["name"] = self.remove_extra_spaces(
            data.get("name")
        )

        data["address"] = self.remove_extra_spaces(
            data.get("address")
        )

        aadhaar = self.clean_string(
            data.get("aadhaar_number")
        )

        if aadhaar:
            aadhaar = aadhaar.replace(" ", "")

        if aadhaar and len(aadhaar) == 12:
            aadhaar = (
                aadhaar[:4]
                + " "
                + aadhaar[4:8]
                + " "
                + aadhaar[8:]
            )
        else:
            aadhaar = None

        data["aadhaar_number"] = aadhaar

        return data