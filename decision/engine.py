from decision.enums import DecisionStatus
from decision.response import DecisionResponse

from decision.requirements import WORKFLOWS
from decision.matcher import Matcher
from decision.confidence import calculate


class DecisionEngine:

    def __init__(self):

        self.matcher = Matcher()

    def decide(

        self,

        workflow: str,

        documents: list,

    ):

        warnings = []

        recommendations = []

        missing_documents = []

        cross_results = {}

        matched_docs = []

        quality_scores = []

        classifier_scores = []

        extraction_scores = []

        matching_scores = []

        # ------------------------------
        # Check Quality
        # ------------------------------

        for doc in documents:

            quality = doc.get("quality", {}).get("score", 1)

            quality_scores.append(quality)

            if quality < 0.60:

                warnings.append(

                    f"{doc['document_type']} has poor image quality."

                )

        if warnings:

            return DecisionResponse(

                status=DecisionStatus.MANUAL_REVIEW,

                confidence=0,

                warnings=warnings,

                recommendations=[

                    "Please upload clearer images."

                ],

            )

        # ------------------------------
        # Check HF Confidence
        # ------------------------------

        for doc in documents:

            confidence = doc.get(

                "classifier",

                {}

            ).get(

                "confidence",

                1,

            )

            classifier_scores.append(confidence)

            if confidence < 0.75:

                return DecisionResponse(

                    status=DecisionStatus.USE_VLM,

                    confidence=confidence,

                    recommendations=[

                        f"Run VLM on {doc['document_type']}."

                    ],

                )

        # ------------------------------
        # Required Documents
        # ------------------------------

        uploaded = [

            d["document_type"]

            for d in documents

        ]

        requirements = WORKFLOWS[workflow]

        for category in requirements.values():

            present = False

            for doc in category:

                if doc in uploaded:

                    present = True

                    matched_docs.append(doc)

                    break

            if not present:

                missing_documents.extend(category)

        if missing_documents:

            return DecisionResponse(

                status=DecisionStatus.NEED_MORE_DOCUMENTS,

                confidence=0,

                missing_documents=missing_documents,

            )

        # ------------------------------
        # Cross Matching
        # ------------------------------

        for i in range(len(documents)):

            for j in range(i + 1, len(documents)):

                d1 = documents[i]

                d2 = documents[j]

                result = self.matcher.compare(

                    d1["fields"],

                    d2["fields"],

                )

                cross_results[

                    f"{d1['document_type']}_vs_{d2['document_type']}"

                ] = result

                if len(result):

                    matching_scores.extend(

                        result.values()

                    )

        # ------------------------------
        # Extraction Score
        # ------------------------------

        for doc in documents:

            fields = doc.get(

                "fields",

                {},

            )

            valid = 0

            total = 0

            for value in fields.values():

                total += 1

                if value not in [

                    None,

                    "",

                    [],

                ]:

                    valid += 1

            extraction_scores.append(

                valid / max(total, 1)

            )

        # ------------------------------
        # Overall Confidence
        # ------------------------------

        quality = sum(quality_scores) / len(quality_scores)

        classifier = sum(classifier_scores) / len(classifier_scores)

        extraction = sum(extraction_scores) / len(extraction_scores)

        matching = (

            sum(matching_scores)

            / len(matching_scores)

            if matching_scores

            else 1

        )

        final_confidence = calculate(

            quality,

            classifier,

            extraction,

            matching,

        )

        # ------------------------------
        # Accept
        # ------------------------------

        return DecisionResponse(

            status=DecisionStatus.ACCEPT,

            confidence=final_confidence,

            cross_document_results=cross_results,

            warnings=warnings,

            recommendations=recommendations,

        )