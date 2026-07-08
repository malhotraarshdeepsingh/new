from pathlib import Path

from vlm.schemas.classification import ClassificationSchema
from vlm.validators.classification_validator import ClassificationValidator

from vlm.schemas.language import LanguageSchema
from vlm.validators.language_validator import LanguageValidator


VLM_REGISTRY = {

    "classification": {

        "prompt": Path(
            "vlm/prompts/classify.txt"
        ),

        "schema": ClassificationSchema,

        "validator": ClassificationValidator(),
    },

    # "language": {

    #     "prompt": Path(
    #         "vlm/prompts/language.txt"
    #     ),

    #     "schema": LanguageSchema,

    #     "validator": LanguageValidator(),
    # },

    # "quality": {

    #     "prompt": Path(
    #         "vlm/prompts/quality.txt"
    #     ),

    #     "schema": QualitySchema,

    #     "validator": QualityValidator(),
    # },

    # "tampering": {

    #     "prompt": Path(
    #         "vlm/prompts/tampering.txt"
    #     ),

    #     "schema": TamperingSchema,

    #     "validator": TamperingValidator(),
    # },
}