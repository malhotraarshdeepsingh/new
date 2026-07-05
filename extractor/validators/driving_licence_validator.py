import re

from .base_validator import BaseValidator


DL_PATTERN = re.compile(
    r"^[A-Z]{2}[0-9]{2}[0-9A-Z]{7,15}$"
)


class DrivingLicenceValidator(BaseValidator):

    def validate(self, data):

        data = self.clone(data)

        for field in [
            "name",
            "father_name",
            "address",
            "blood_group",
            "vehicle_classes",
        ]:

            data[field] = self.remove_extra_spaces(
                data.get(field)
            )

        dl = self.upper(
            data.get("licence_number")
        )

        if dl:
            dl = dl.replace(" ", "")

        if dl and not DL_PATTERN.match(dl):
            dl = None

        data["licence_number"] = dl

        return data