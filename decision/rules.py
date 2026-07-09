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
        ("gender", "gender"),
    ],

    ("pan", "driving_licence"): [
        ("name", "name"),
        ("father_name", "father_name"),
        ("date_of_birth", "date_of_birth"),
    ],

    ("pan", "voter_id"): [
        ("name", "name"),
        ("father_name", "father_name"),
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
        ("father_name", "father_name")
    ],

    ("aadhaar", "passport"): [
        ("name", "full_name"),
        ("date_of_birth", "date_of_birth"),
        ("gender", "gender"),
    ],

    ("aadhaar", "driving_licence"): [
        ("name", "name"),
        ("date_of_birth", "date_of_birth"),
        ("address", "address"),
    ],

    ("aadhaar", "utility_bill"): [
        ("name", "name"),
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

    ("aadhaar", "voter_id"): [
        ("name", "name"),
        ("date_of_birth", "date_of_birth"),
        ("address", "address"),
    ],

    ("passport", "driving_licence"): [
        ("full_name", "name"),
        ("date_of_birth", "date_of_birth"),
        ("father_name", "father_name"),
    ],

    ("passport", "voter_id"): [
        ("full_name", "name"),
        ("father_name", "father_name"),
        ("date_of_birth", "date_of_birth"),
    ],

    ("passport", "utility_bill"): [
        ("full_name", "name"),
    ],

    ("passport", "bank_statement"): [
        ("full_name", "account_holder_name"),
    ],

    ("passport", "passbook"): [
        ("full_name", "account_holder_name"),
        ("father_name", "father_name")
    ],

    ("driving_licence", "voter_id"): [
        ("name", "name"),
        ("father_name", "father_name"),
        ("date_of_birth", "date_of_birth"),
        ("address", "address"),
    ],

    ("driving_licence", "utility_bill"): [
        ("name", "name"),
        ("address", "address"),
    ],

    ("driving_licence", "bank_statement"): [
        ("name", "account_holder_name"),
        ("address", "address"),
    ],

    ("driving_licence", "passbook"): [
        ("name", "account_holder_name"),
        ("address", "address"),
        ("father_name", "father_name")
    ],

    ("voter_id", "utility_bill"): [
        ("name", "name"),
        ("address", "address"),
    ],

    ("voter_id", "bank_statement"): [
        ("name", "account_holder_name"),
        ("address", "address"),
    ],

    ("voter_id", "passbook"): [
        ("name", "account_holder_name"),
        ("address", "address"),
        ("father_name", "father_name")
    ],

    ("passbook", "bank_statement"): [
        ("account_holder_name", "account_holder_name"),
        ("account_number", "account_number"),
        ("ifsc", "ifsc"),
        ("father_name", "father_name"),
        ("address", "address"),
        ("bank_name", "bank_name"),
        ("branch_name", "branch_name"),
        ("customer_id", "customer_id"),
        ("account_type", "account_type"),
    ],

    ("utility_bill", "passbook"): [
        ("name", "account_holder_name"),
        ("address", "address"),
    ],

    ("utility_bill", "bank_statement"): [
        ("name", "account_holder_name"),
        ("address", "address"),
    ],

    ("gst_certificate", "business_pan"): [
        ("pan", "pan"),
        ("trade_name", "entity_name")
    ],

    ("gst_certificate", "cin_certificate"): [
        ("trade_name", "company_name"),
        ("state", "state"),
    ],

    ("gst_certificate", "bank_statement"): [
        ("legal_name", "account_holder_name"),
    ],

    ("gst_certificate", "passbook"): [
        ("legal_name", "account_holder_name"),
    ],

    ("gst_certificate", "shop_establishment"): [
        ("trade_name", "establishment_name"),
        ("address", "address"),
        ("state", "state"),
    ],

    ("business_pan", "shop_establishment"): [
        ("entity_name", "establishment_name"),
    ],

    ("cin_certificate", "business_pan"): [
        ("company_name", "entity_name"),
        ("company_type", "entity_type"),
    ],

    ("cin_certificate", "shop_establishment"): [
        ("company_name", "establishment_name"),
        ("state", "state"),
    ],

    ("shop_establishment", "partnership"): [
        ("establishment_name", "firm_name"),
    ],

    ("partnership", "gst_certificate"): [
        ("firm_name", "trade_name"),
    ],

    ("partnership", "business_pan"): [
        ("firm_name", "entity_name"),
    ],

    ("partnership", "cin_certificate"): [
        ("firm_name", "company_name"),
    ]

}