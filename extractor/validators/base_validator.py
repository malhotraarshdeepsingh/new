from abc import ABC, abstractmethod
from copy import deepcopy


class BaseValidator(ABC):
    """
    Base class for all validators.
    """

    def __call__(self, data: dict) -> dict:
        return self.validate(data)

    @abstractmethod
    def validate(self, data: dict) -> dict:
        """
        Validate and normalize extracted fields.
        """
        pass

    @staticmethod
    def clean_string(value):

        if value is None:
            return None

        if not isinstance(value, str):
            value = str(value)

        value = value.strip()

        if value == "":
            return None

        return value

    @staticmethod
    def upper(value):

        value = BaseValidator.clean_string(value)

        if value is None:
            return None

        return value.upper()

    @staticmethod
    def remove_extra_spaces(value):

        value = BaseValidator.clean_string(value)

        if value is None:
            return None

        return " ".join(value.split())

    @staticmethod
    def clone(data):

        return deepcopy(data)