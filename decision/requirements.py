from .enums import Workflow


WORKFLOW_REQUIREMENTS = {

    Workflow.KYC: {

        "identity": [

            "aadhaar",

            "passport",

            "driving_licence",

            "voter_id",

        ],

        "tax": [

            "pan",

        ],

        "address": [

            "utility_bill",

            "bank_statement",

            "passbook",

            "voter_id",

        ],
    },

    Workflow.KYB: {

        "business_identity": [

            "gst_certificate",

            "cin_certificate",

            "business_pan",

        ],

        "business_address": [

            "shop_establishment",

            "bank_statement",

        ],

        "constitution": [

            "partnership",

            "cin_certificate",

        ],
    },

}