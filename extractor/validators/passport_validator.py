import re

from .base_validator import BaseValidator


PASSPORT_PATTERN = re.compile(
    r"^[A-Z][0-9]{7}$"
)


class PassportValidator(BaseValidator):

    def validate(self, data):

        data = self.clone(data)

        for field in [
            "surname",
            "given_names",
            "nationality",
            "place_of_birth",
            "place_of_issue",
            "father_name",
            "mother_name",
            "spouse_name",
            "address",
        ]:

            data[field] = self.remove_extra_spaces(
                data.get(field)
            )

        passport = self.upper(
            data.get("passport_number")
        )

        if passport:
            passport = passport.replace(" ", "")

        if passport and not PASSPORT_PATTERN.match(passport):
            passport = None

        data["passport_number"] = passport

        names = []

        if data.get("given_names"):
            names.append(data["given_names"])

        if data.get("surname"):
            names.append(data["surname"])

        data["full_name"] = (
            " ".join(names)
            if names
            else None
        )

        return data