from pathlib import Path

from extractor.schemas.pan import PanSchema
from extractor.schemas.aadhaar import AadhaarSchema
from extractor.schemas.passport import PassportSchema
from extractor.schemas.driving_licence import DrivingLicenceSchema
from extractor.schemas.voter_id import VoterIDSchema
from extractor.schemas.utility_bill import UtilityBillSchema
from extractor.schemas.bank_statement import BankStatementSchema
from extractor.schemas.cancelled_cheque import CancelledChequeSchema
from extractor.schemas.cin_certificate import CINCertificateSchema
from extractor.schemas.partnership import PartnershipSchema
from extractor.schemas.shop_establishment import ShopEstablishmentSchema
from extractor.schemas.passbook import PassbookSchema


from extractor.validators.pan_validator import PANValidator
from extractor.validators.aadhaar_validator import AadhaarValidator
from extractor.validators.passport_validator import PassportValidator
from extractor.validators.driving_licence_validator import DrivingLicenceValidator
from extractor.validators.voter_id_validator import VoterIDValidator
from extractor.validators.utility_bill_validator import UtilityBillValidator
from extractor.validators.bank_statement_validator import BankStatementValidator
from extractor.validators.cancelled_cheque_validator import CancelledChequeValidator
from extractor.validators.cin_certificate_validator import CINCertificateValidator
from extractor.validators.partnership_validator import PartnershipValidator
from extractor.validators.shop_establishment_validator import ShopEstablishmentValidator
from extractor.validators.passbook_validator import PassbookValidator


DOCUMENT_REGISTRY = {

    "pan": {

        "prompt": Path(
            "extractor/prompts/pan.txt"
        ),

        "schema": PanSchema,

        "validator": PANValidator(),
    },

    "aadhaar": {
    
        "prompt": Path(
            "extractor/prompts/aadhaar.txt"
        ),
    
        "schema": AadhaarSchema,
    
        "validator": AadhaarValidator(),
    },

    "passport": {

        "prompt": Path(
            "extractor/prompts/passport.text"
        ),

        "schema": PassportSchema,

        "validator": PassportValidator(),
    },

    "driving_licence": {

        "prompt": Path(
            "extractor/prompts/driving_licence.txt"
        ),

        "schema": DrivingLicenceSchema,

        "validator": DrivingLicenceValidator(),
    },

    "voter_id": {

        "prompt": Path(
            "extractor/prompts/voter_id.txt"
        ),

        "schema": VoterIDSchema,

        "validator": VoterIDValidator(),
    },

    "utility_bill": {

        "prompt": Path(
            "extractor/prompts/utility_bill.txt"
        ),

        "schema": UtilityBillSchema,

        "validator": UtilityBillValidator(),
    },

    "bank_statement": {

        "prompt": Path(
            "extractor/prompts/bank_statement.txt"
        ),

        "schema": BankStatementSchema,

        "validator": BankStatementValidator(),
    },

    "cancelled_cheque": {

        "prompt": Path(
            "extractor/prompts/cancelled_cheque.txt"
        ),

        "schema": CancelledChequeSchema,

        "validator": CancelledChequeValidator(),
    },

    "cin_certificate": {

        "prompt": Path(
            "extractor/prompts/cin_certificate.txt"
        ),

        "schema": CINCertificateSchema,

        "validator": CINCertificateValidator(),
    },

    "buisness_certificate": {

        "prompt": Path(
            "extractor/prompts/business_certificate.txt"
        ),

        "schema": CINCertificateSchema,

        "validator": CINCertificateValidator(),
    },

    "partnership": {
        
        "prompt": Path(
            "extractor/prompts/partnership.txt"
        ),

        "schema": PartnershipSchema,

        "validator": PartnershipValidator(),
    },

    "shop_establishment": {

        "prompt": Path(
            "extractor/prompts/shop_establishment.txt"
        ),

        "schema": ShopEstablishmentSchema,

        "validator": ShopEstablishmentValidator(),
    },

    "passbook": {

        "prompt": Path(
            "extractor/prompts/passbook.txt"
        ),

        "schema": PassbookSchema,

        "validator": PassbookValidator(),
    },

}