import re

from rapidfuzz import fuzz

from .response import CrossDocumentMatch
from .rules import MATCH_RULES


NAME_FIELDS = {

    "name",
    "father_name",
    "mother_name",
    "spouse_name",
    "owner_name",
    "legal_name",
    "trade_name",
    "firm_name",
    "entity_name",
    "company_name",
    "establishment_name",
    "account_holder_name",
    "given_names",

}

EXACT_FIELDS = {

    "aadhaar_number",
    "pan_number",
    "pan",
    "passport_number",
    "licence_number",
    "voter_id",
    "gstin",
    "cin",
    "ifsc",
    "micr",
    "account_number",

}


class Matcher:

    def __init__(

        self,

        threshold=75.0,

    ):

        self.threshold = threshold

    def normalize(

        self,

        field,

        value,

    ):

        if value is None:

            return ""

        value = str(value).strip().lower()

        if field in NAME_FIELDS:

            value = re.sub(

                r"^(mr|mrs|ms|miss|dr|shri|smt)\.?\s+",

                "",

                value,

            )

        value = re.sub(

            r"[^\w\s]",

            " ",

            value,

        )

        value = " ".join(

            value.split()

        )

        if field in EXACT_FIELDS:

            value = value.replace(

                " ",

                "",

            ).upper()

        if "date" in field:

            value = (

                value

                .replace("/", "-")

                .replace(".", "-")

            )

        return value

    def similarity(

        self,

        field,

        value1,

        value2,

    ):

        value1 = self.normalize(

            field,

            value1,

        )

        value2 = self.normalize(

            field,

            value2,

        )

        if not value1 or not value2:

            return 0.0

        if field in EXACT_FIELDS:

            return 100.0 if value1 == value2 else 0.0

        return float(

            fuzz.WRatio(

                value1,

                value2,

            )

        )

    def match(

        self,

        documents,

    ):

        matches = []

        lookup = {

            d["document_type"]: d

            for d in documents

        }

        for pair, fields in MATCH_RULES.items():

            if pair[0] not in lookup:

                continue

            if pair[1] not in lookup:

                continue

            doc1 = lookup[pair[0]]

            doc2 = lookup[pair[1]]

            field_scores = []

            scores = []

            for field1, field2 in fields:

                value1 = doc1["fields"].get(field1)

                value2 = doc2["fields"].get(field2)

                score = self.similarity(

                    field1,

                    value1,

                    value2,

                )

                field_scores.append(

                    {

                        "field": field1,

                        "left_label": field1,

                        "right_label": field2,

                        "left_value": value1,

                        "right_value": value2,

                        "score": round(score, 2),

                    }

                )

                scores.append(score)

            overall = (

                sum(scores) / len(scores)

                if scores

                else 0

            )

            matches.append(

                CrossDocumentMatch(

                    document_1=pair[0],

                    document_2=pair[1],

                    score=round(

                        overall,

                        2,

                    ),

                    matched_fields=field_scores,

                )

            )

        return matches