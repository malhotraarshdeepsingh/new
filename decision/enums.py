from enum import Enum


class Workflow(str, Enum):

    KYC = "kyc"

    KYB = "kyb"


class DecisionStatus(str, Enum):

    ACCEPT = "accept"

    MANUAL_REVIEW = "manual_review"

    NEED_MORE_DOCUMENTS = "need_more_documents"

    USE_VLM = "use_vlm"

    RETAKE_IMAGE = "retake_image"

    REJECT = "reject"


class RecommendationType(str, Enum):

    RETAKE_IMAGE = "retake_image"

    UPLOAD_DOCUMENT = "upload_document"

    RUN_VLM = "run_vlm"

    MANUAL_REVIEW = "manual_review"

    NONE = "none"