from .response import Issue


class QualityChecker:

    def __init__(

        self,

        threshold=0.70,

    ):

        self.threshold = threshold

    def evaluate(

        self,

        documents,

    ):

        issues = []

        warnings = []

        passed = True

        for document in documents:

            quality = document.get(

                "quality",

                {},

            ).get(
                "processed",
                {},
            )

            score = quality.get(

                "score",

                1.0,

            )

            score = float(score) / 100

            if score < self.threshold:

                passed = False

                issues.append(

                    Issue(

                        code="LOW_QUALITY",

                        message=f"{document['document_type']} has poor image quality.",

                        severity="error",

                    )

                )

            if quality["blur"]["blurry"]:

                warnings.append(

                    f"{document['document_type']}: Blur detected."

                )

            if quality["glare"]["present"]:

                warnings.append(

                    f"{document['document_type']}: Glare detected."

                )

            if quality["skew"]["needs_correction"]:

                warnings.append(

                    f"{document['document_type']}: Excessive tilt."

                )

        return {

            "passed": passed,

            "issues": issues,

            "warnings": warnings,

        }