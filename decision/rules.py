"""
Cross-document matching rules.

Each tuple represents two document types that should be compared.
The listed fields are expected to match.
"""

MATCH_RULES = {

    ("pan", "aadhaar"): [
        "name",
        "dob",
    ],

    ("pan", "passport"): [
        "name",
        "dob",
    ],

    ("pan", "driving_licence"): [
        "name",
        "dob",
    ],

    ("pan", "voter_id"): [
        "name",
    ],

    ("aadhaar", "passport"): [
        "name",
        "dob",
    ],

    ("aadhaar", "driving_licence"): [
        "name",
        "dob",
        "address",
    ],

    ("aadhaar", "utility_bill"): [
        "address",
    ],

    ("aadhaar", "bank_statement"): [
        "name",
        "address",
    ],

    ("aadhaar", "passbook"): [
        "name",
    ],

    ("gst_certificate", "business_pan"): [
        "pan_number",
    ],

    ("gst_certificate", "cin_certificate"): [
        "company_name",
    ],

    ("gst_certificate", "shop_establishment"): [
        "business_name",
        "address",
    ],

    ("cin_certificate", "business_pan"): [
        "company_name",
    ],

}