import re
from copy import deepcopy


class Redactor:

    def __init__(self, enabled: bool = True):
        self.enabled = enabled

    def _pan(self, value):

        if not value:
            return value

        value = value.strip().upper()

        if len(value) != 10:
            return value

        return value[:5] + "****" + value[-1]

    def _aadhaar(self, value):

        if not value:
            return value

        digits = re.sub(r"\D", "", value)

        if len(digits) != 12:
            return value

        return "XXXX XXXX " + digits[-4:]

    def _passport(self, value):

        if not value:
            return value

        if len(value) < 4:
            return value

        return value[:1] + "*" * (len(value) - 3) + value[-2:]

    def _gst(self, value):

        if not value:
            return value

        if len(value) < 6:
            return value

        return value[:2] + "*" * (len(value) - 6) + value[-4:]

    def _cin(self, value):

        if not value:
            return value

        if len(value) < 8:
            return value

        return value[:4] + "*" * (len(value) - 8) + value[-4:]

    def _account(self, value):

        if not value:
            return value

        digits = re.sub(r"\D", "", value)

        if len(digits) < 6:
            return value

        return "*" * (len(digits) - 4) + digits[-4:]

    def _ifsc(self, value):

        if not value:
            return value

        if len(value) != 11:
            return value

        return value[:4] + "******" + value[-1]

    def _phone(self, value):

        if not value:
            return value

        digits = re.sub(r"\D", "", value)

        if len(digits) != 10:
            return value

        return "XXXXXX" + digits[-4:]

    def _email(self, value):

        if not value:
            return value

        if "@" not in value:
            return value

        name, domain = value.split("@", 1)

        if len(name) <= 2:
            return "*" * len(name) + "@" + domain

        return name[:2] + "*" * (len(name) - 2) + "@" + domain

    def redact(self, data: dict):

        if not self.enabled:
            return data

        result = deepcopy(data)

        mapping = {

            "pan": self._pan,
            "business_pan": self._pan,

            "aadhaar_number": self._aadhaar,

            "passport_number": self._passport,

            "gst_number": self._gst,

            "cin_number": self._cin,

            "account_number": self._account,

            "ifsc": self._ifsc,

            "phone": self._phone,

            "mobile": self._phone,

            "email": self._email,
        }

        for field, func in mapping.items():

            if field in result:

                result[field] = func(result[field])

        return result