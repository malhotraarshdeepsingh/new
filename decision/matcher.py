from rapidfuzz import fuzz

from .rules import MATCH_RULES
from .response import CrossDocumentMatch


class Matcher:

    def __init__(
        self,
        threshold: float = 75.0,
    ):
        self.threshold = threshold

    def similarity(
        self,
        value1,
        value2,
    ):

        if not value1 or not value2:
            return 0.0

        return float(
            fuzz.token_sort_ratio(
                str(value1),
                str(value2),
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

            field_scores = {}

            scores = []

            for field in fields:

                score = self.similarity(

                    doc1["fields"].get(field),

                    doc2["fields"].get(field),

                )

                field_scores[field] = round(
                    score,
                    2,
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

                    score=round(overall, 2),

                    matched_fields=field_scores,

                )

            )

        return matches