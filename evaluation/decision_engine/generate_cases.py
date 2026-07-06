import json
from copy import deepcopy
from pathlib import Path

# ==========================================================
# Configuration
# ==========================================================

OUTPUT_DIR = Path(__file__).parent / "test_cases"

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

# ==========================================================
# Helpers
# ==========================================================

def save_case(category, name, data):

    folder = OUTPUT_DIR / category

    folder.mkdir(
        parents=True,
        exist_ok=True,
    )

    with open(
        folder / f"{name}.json",
        "w",
        encoding="utf-8",
    ) as f:

        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False,
        )


def quality(
    score=0.95,
    blur=False,
    glare=False,
    tilt=0,
):

    return {

        "score": score,

        "blur": blur,

        "glare": glare,

        "tilt": tilt,

    }


def classification(
    confidence=0.99,
):

    return {

        "confidence": confidence,

    }


# ==========================================================
# Document Builders
# ==========================================================

def make_pan():

    return {

        "document_type": "pan",

        "quality": quality(),

        "classification": classification(),

        "fields": {

            "name": "Rahul Sharma",

            "father_name": "Rakesh Sharma",

            "dob": "01/01/2000",

            "pan_number": "ABCDE1234F",

        },

    }


def make_aadhaar():

    return {

        "document_type": "aadhaar",

        "quality": quality(),

        "classification": classification(),

        "fields": {

            "name": "Rahul Sharma",

            "dob": "01/01/2000",

            "gender": "Male",

            "aadhaar_number": "123412341234",

            "address": "Delhi",

        },

    }


def make_passport():

    return {

        "document_type": "passport",

        "quality": quality(),

        "classification": classification(),

        "fields": {

            "name": "Rahul Sharma",

            "dob": "01/01/2000",

            "passport_number": "P1234567",

            "nationality": "Indian",

        },

    }


def make_driving_licence():

    return {

        "document_type": "driving_licence",

        "quality": quality(),

        "classification": classification(),

        "fields": {

            "name": "Rahul Sharma",

            "dob": "01/01/2000",

            "licence_number": "DL0123456789",

        },

    }


def make_voter():

    return {

        "document_type": "voter_id",

        "quality": quality(),

        "classification": classification(),

        "fields": {

            "name": "Rahul Sharma",

            "dob": "01/01/2000",

            "voter_id": "ABC1234567",

        },

    }


# ==========================================================
# KYB Documents
# ==========================================================

def make_business_pan():

    return {

        "document_type": "business_pan",

        "quality": quality(),

        "classification": classification(),

        "fields": {

            "business_name": "ABC Pvt Ltd",

            "pan_number": "ABCDE1234F",

        },

    }


def make_gst():

    return {

        "document_type": "gst_certificate",

        "quality": quality(),

        "classification": classification(),

        "fields": {

            "business_name": "ABC Pvt Ltd",

            "gstin": "07ABCDE1234F1Z5",

        },

    }


def make_cin():

    return {

        "document_type": "cin_certificate",

        "quality": quality(),

        "classification": classification(),

        "fields": {

            "business_name": "ABC Pvt Ltd",

            "cin": "L12345DL2024PTC123456",

        },

    }


def make_partnership():

    return {

        "document_type": "partnership",

        "quality": quality(),

        "classification": classification(),

        "fields": {

            "firm_name": "ABC Traders",

        },

    }


def make_shop():

    return {

        "document_type": "shop_establishment",

        "quality": quality(),

        "classification": classification(),

        "fields": {

            "business_name": "ABC Store",

        },

    }


# ==========================================================
# Utility Documents
# ==========================================================

def make_bank_statement():

    return {

        "document_type": "bank_statement",

        "quality": quality(),

        "classification": classification(),

        "fields": {

            "account_holder_name": "Rahul Sharma",

            "account_number": "1234567890",

            "ifsc": "SBIN0001234",

        },

    }


def make_passbook():

    return {

        "document_type": "passbook",

        "quality": quality(),

        "classification": classification(),

        "fields": {

            "account_holder_name": "Rahul Sharma",

            "account_number": "1234567890",

        },

    }


def make_utility_bill():

    return {

        "document_type": "utility_bill",

        "quality": quality(),

        "classification": classification(),

        "fields": {

            "consumer_name": "Rahul Sharma",

            "address": "Delhi",

        },

    }


# ==========================================================
# Workflow Builder
# ==========================================================

def make_case(
    case_id,
    workflow,
    documents,
    expected,
):

    return {

        "case_id": case_id,

        "workflow": workflow,

        "documents": deepcopy(documents),

        "expected_decision": expected,

    }

# ==========================================================
# Approval Cases
# ==========================================================

def generate_approval_cases():

    save_case(
        "approvals",
        "approval_001",
        make_case(
            "APPROVAL_001",
            "kyc",
            [
                make_pan(),
                make_aadhaar(),
                make_passport(),
                make_driving_licence(),
                make_voter(),
                make_bank_statement(),
                make_passbook(),
                make_utility_bill(),
            ],
            "ACCEPT",
        ),
    )

    save_case(
        "approvals",
        "approval_002",
        make_case(
            "APPROVAL_002",
            "kyc",
            [
                make_pan(),
                make_passport(),
                make_driving_licence(),
                make_voter(),
                make_bank_statement(),
                make_passbook(),
            ],
            "ACCEPT",
        ),
    )

    save_case(
        "approvals",
        "approval_003",
        make_case(
            "APPROVAL_003",
            "kyc",
            [
                make_pan(),
                make_driving_licence(),
                make_voter(),
                make_bank_statement(),
                make_passbook(),
                make_utility_bill(),
            ],
            "ACCEPT",
        ),
    )

    save_case(
        "approvals",
        "approval_004",
        make_case(
            "APPROVAL_004",
            "kyb",
            [
                make_business_pan(),
                make_gst(),
                make_cin(),
                make_shop(),
                make_bank_statement(),
                make_passbook(),
                make_utility_bill(),
            ],
            "ACCEPT",
        ),
    )

    save_case(
        "approvals",
        "approval_005",
        make_case(
            "APPROVAL_005",
            "kyb",
            [
                make_business_pan(),
                make_partnership(),
                make_gst(),
                make_shop(),
                make_bank_statement(),
            ],
            "ACCEPT",
        ),
    )


# ==========================================================
# Manual Review Cases
# ==========================================================

def generate_review_cases():

    pan = make_pan()
    aadhaar = make_aadhaar()

    aadhaar["fields"]["name"] = "Rahul Verma"

    save_case(
        "review",
        "review_001",
        make_case(
            "REVIEW_001",
            "kyc",
            [
                pan,
                aadhaar,
            ],
            "MANUAL_REVIEW",
        ),
    )

    pan = make_pan()
    aadhaar = make_aadhaar()

    aadhaar["fields"]["dob"] = "02/01/2000"

    save_case(
        "review",
        "review_002",
        make_case(
            "REVIEW_002",
            "kyc",
            [
                pan,
                aadhaar,
            ],
            "MANUAL_REVIEW",
        ),
    )

    pan = make_pan()

    pan["quality"]["blur"] = True

    save_case(
        "review",
        "review_003",
        make_case(
            "REVIEW_003",
            "kyc",
            [
                pan,
                make_aadhaar(),
            ],
            "MANUAL_REVIEW",
        ),
    )

    pan = make_pan()

    pan["quality"]["tilt"] = 20

    save_case(
        "review",
        "review_004",
        make_case(
            "REVIEW_004",
            "kyc",
            [
                pan,
                make_aadhaar(),
            ],
            "MANUAL_REVIEW",
        ),
    )


# ==========================================================
# Low Quality Cases
# ==========================================================

def generate_quality_cases():

    pan = make_pan()

    pan["quality"]["score"] = 0.40

    save_case(
        "low_quality",
        "quality_001",
        make_case(
            "QUALITY_001",
            "kyc",
            [
                pan,
            ],
            "RETAKE_IMAGE",
        ),
    )

    pan = make_pan()

    pan["quality"]["score"] = 0.55
    pan["quality"]["blur"] = True

    save_case(
        "low_quality",
        "quality_002",
        make_case(
            "QUALITY_002",
            "kyc",
            [
                pan,
            ],
            "RETAKE_IMAGE",
        ),
    )

    pan = make_pan()

    pan["quality"]["score"] = 0.60
    pan["quality"]["glare"] = True

    save_case(
        "low_quality",
        "quality_003",
        make_case(
            "QUALITY_003",
            "kyc",
            [
                pan,
            ],
            "RETAKE_IMAGE",
        ),
    )


# ==========================================================
# Low Classifier Confidence
# ==========================================================

def generate_classifier_cases():

    pan = make_pan()

    pan["classification"]["confidence"] = 0.42

    save_case(
        "low_classifier",
        "classifier_001",
        make_case(
            "CLASSIFIER_001",
            "kyc",
            [
                pan,
            ],
            "USE_VLM",
        ),
    )

    aadhaar = make_aadhaar()

    aadhaar["classification"]["confidence"] = 0.55

    save_case(
        "low_classifier",
        "classifier_002",
        make_case(
            "CLASSIFIER_002",
            "kyc",
            [
                aadhaar,
            ],
            "USE_VLM",
        ),
    )


# ==========================================================
# Missing Document Cases
# ==========================================================

def generate_missing_document_cases():

    save_case(
        "missing_documents",
        "missing_001",
        make_case(
            "MISSING_001",
            "kyc",
            [
                make_pan(),
            ],
            "NEED_MORE_DOCUMENTS",
        ),
    )

    save_case(
        "missing_documents",
        "missing_002",
        make_case(
            "MISSING_002",
            "kyb",
            [
                make_business_pan(),
            ],
            "NEED_MORE_DOCUMENTS",
        ),
    )

    save_case(
        "missing_documents",
        "missing_003",
        make_case(
            "MISSING_003",
            "kyb",
            [
                make_business_pan(),
                make_gst(),
            ],
            "NEED_MORE_DOCUMENTS",
        ),
    )

# ==========================================================
# Edge Cases
# ==========================================================

def generate_edge_cases():

    # Empty fields
    pan = make_pan()

    pan["fields"]["name"] = ""
    pan["fields"]["father_name"] = ""

    save_case(
        "edge_cases",
        "edge_001",
        make_case(
            "EDGE_001",
            "kyc",
            [
                pan,
                make_aadhaar(),
            ],
            "MANUAL_REVIEW",
        ),
    )

    # Missing DOB
    pan = make_pan()

    pan["fields"]["dob"] = None

    save_case(
        "edge_cases",
        "edge_002",
        make_case(
            "EDGE_002",
            "kyc",
            [
                pan,
                make_aadhaar(),
            ],
            "MANUAL_REVIEW",
        ),
    )

    # Very low extraction completeness
    pan = make_pan()

    pan["fields"] = {
        "name": "Rahul Sharma",
    }

    save_case(
        "edge_cases",
        "edge_003",
        make_case(
            "EDGE_003",
            "kyc",
            [
                pan,
                make_aadhaar(),
            ],
            "MANUAL_REVIEW",
        ),
    )

    # Mixed warnings
    pan = make_pan()

    pan["quality"]["blur"] = True
    pan["quality"]["glare"] = True
    pan["quality"]["tilt"] = 15

    save_case(
        "edge_cases",
        "edge_004",
        make_case(
            "EDGE_004",
            "kyc",
            [
                pan,
                make_aadhaar(),
            ],
            "RETAKE_IMAGE",
        ),
    )


# ==========================================================
# Generator
# ==========================================================

def generate_all():

    print("=" * 70)
    print("Generating Decision Engine Benchmark")
    print("=" * 70)

    generate_approval_cases()
    print("✓ Approval cases")

    generate_review_cases()
    print("✓ Review cases")

    generate_quality_cases()
    print("✓ Low quality cases")

    generate_classifier_cases()
    print("✓ Low classifier cases")

    generate_missing_document_cases()
    print("✓ Missing document cases")

    generate_edge_cases()
    print("✓ Edge cases")

    total = len(
        list(
            OUTPUT_DIR.rglob("*.json")
        )
    )

    print()
    print("=" * 70)
    print(f"Generated {total} benchmark cases.")
    print(f"Location : {OUTPUT_DIR}")
    print("=" * 70)


# ==========================================================
# Main
# ==========================================================

if __name__ == "__main__":

    generate_all()