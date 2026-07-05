from enum import Enum


class DecisionStatus(str, Enum):

    ACCEPT = "accept"

    MANUAL_REVIEW = "manual_review"

    NEED_MORE_DOCUMENTS = "need_more_documents"

    USE_VLM = "use_vlm"

    REJECT = "reject"