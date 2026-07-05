import re

from .base_validator import BaseValidator


VOTER_PATTERN = re.compile(
    r"^[A-Z]{3}[0-9]{7}$"
)


class VoterIDValidator(BaseValidator):

    def validate(self, data):

        data = self.clone(data)

        for field in [
            "name",
            "father_name",
            "address",
            "gender",
        ]:

            data[field] = self.remove_extra_spaces(
                data.get(field)
            )

        voter = self.upper(
            data.get("voter_id")
        )

        if voter:
            voter = voter.replace(" ", "")

        if voter and not VOTER_PATTERN.match(voter):
            voter = None

        data["voter_id"] = voter

        return data