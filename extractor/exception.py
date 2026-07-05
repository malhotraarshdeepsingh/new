class ExtractorError(Exception):
    pass


class PromptNotFoundError(ExtractorError):
    pass


class InvalidLLMResponse(ExtractorError):
    pass


class ValidationFailed(ExtractorError):
    pass