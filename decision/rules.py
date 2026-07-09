"""
Cross-document matching rules.

Each tuple represents two document types that should be compared.
The listed fields are expected to match.
"""

MATCH_RULES = {

    ("pan", "aadhaar"): [
        ("name", "name"),
        ("date_of_birth", "date_of_birth"),
    ],

    ("pan", "passport"): [
        ("name", "full_name"),
        ("date_of_birth", "date_of_birth"),
    ],

    ("pan", "driving_licence"): [
        ("name", "name"),
        ("date_of_birth", "date_of_birth"),
    ],

    ("pan", "voter_id"): [
        ("name", "name"),
        ("date_of_birth", "date_of_birth"),
    ],

    ("pan", "utility_bill"): [
        ("name", "name"),
    ],

    ("pan", "bank_statement"): [
        ("name", "account_holder_name"),
    ],

    ("pan", "passbook"): [
        ("name", "account_holder_name"),
    ],

    ("aadhaar", "passport"): [
        ("name", "full_name"),
        ("date_of_birth", "date_of_birth"),
    ],

    ("aadhaar", "driving_licence"): [
        ("name", "name"),
        ("date_of_birth", "date_of_birth"),
        ("address", "address"),
    ],

    ("aadhaar", "utility_bill"): [
        ("address", "address"),
    ],

    ("aadhaar", "bank_statement"): [
        ("name", "account_holder_name"),
        ("address", "address"),
    ],

    ("aadhaar", "passbook"): [
        ("name", "account_holder_name"),
        ("address", "address"),
    ],

    ("gst_certificate", "business_pan"): [
        ("pan", "pan_number"),
    ],

    ("gst_certificate", "cin_certificate"): [
        ("trade_name", "company_name"),
    ],

    ("gst_certificate", "shop_establishment"): [
        ("trade_name", "establishment_name"),
        ("address", "address"),
    ],

    ("cin_certificate", "business_pan"): [
        ("company_name", "entity_name"),
    ],

}