from typing import Literal


VALID_DOCUMENT_TYPES = {
    "pan",
    "aadhaar",
    "passport",
    "driving_licence",
    "voter_id",
    "gst_certificate",
    "certificate_of_incorporation",
    "business_pan",
    "partnership_deed",
    "shop_establishment",
    "utility_bill",
    "bank_statement",
    "passbook",
    "cancelled_cheque",
    "unknown",
}


class ClassificationValidator:

    def __call__(self, data: dict) -> dict:

        document_type = (
            data["document_type"]
            .strip()
            .lower()
        )

        if document_type not in VALID_DOCUMENT_TYPES:
            document_type = "unknown"

        confidence = float(data["confidence"])

        confidence = max(
            0.0,
            min(
                confidence,
                1.0,
            ),
        )

        reason = data["reason"].strip()

        return {
            "document_type": document_type,
            "confidence": confidence,
            "reason": reason,
        }