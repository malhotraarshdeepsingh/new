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

            pages = document.get(

                "pages",

                [],

            )

            if not pages:

                continue

            for index, page in enumerate(

                pages,

                start=1,

            ):

                quality = page.get(

                    "quality",

                    {},

                ).get(

                    "processed",

                    {},

                )

                score = float(

                    quality.get(

                        "score",

                        100,

                    )

                ) / 100

                if score < self.threshold:

                    passed = False

                    issues.append(

                        Issue(

                            code="LOW_QUALITY",

                            message=(
                                f"{document['document_type']} "
                                f"(Page {index}) has poor image quality."
                            ),

                            severity="error",

                        )

                    )

                if quality.get(

                    "blur",

                    {},

                ).get(

                    "blurry",

                    False,

                ):

                    warnings.append(

                        f"{document['document_type']} "
                        f"(Page {index}): Blur detected."

                    )

                if quality.get(

                    "glare",

                    {},

                ).get(

                    "present",

                    False,

                ):

                    warnings.append(

                        f"{document['document_type']} "
                        f"(Page {index}): Glare detected."

                    )

                if quality.get(

                    "skew",

                    {},

                ).get(

                    "needs_correction",

                    False,

                ):

                    warnings.append(

                        f"{document['document_type']} "
                        f"(Page {index}): Excessive tilt."

                    )

        return {

            "passed": passed,

            "issues": issues,

            "warnings": warnings,

        }