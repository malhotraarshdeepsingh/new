class ConfidenceCalculator:

    def __init__(

        self,

        quality_weight=0.25,

        classifier_weight=0.25,

        extraction_weight=0.25,

        matching_weight=0.25,

    ):

        self.quality_weight = quality_weight

        self.classifier_weight = classifier_weight

        self.extraction_weight = extraction_weight

        self.matching_weight = matching_weight

    def calculate(

        self,

        documents,

        cross_matches,

    ):

        quality = []

        classifier = []

        extraction = []

        matching = []

        for document in documents:

            processed_quality = (

                document.get(

                    "quality",

                    {}

                ).get(

                    "processed",

                    {}

                )

            )

            quality.append(

                processed_quality.get(

                    "score",

                    100,

                ) / 100

            )

            classifier.append(

                document.get(

                    "classification",

                    {}

                ).get(

                    "confidence",

                    1,

                ) / 100

            )

            fields = document.get(

                "fields",

                {},

            )

            total = len(fields)

            present = len(

                [

                    v

                    for v in fields.values()

                    if v not in [

                        None,

                        "",

                    ]

                ]

            )

            extraction.append(

                present / max(total, 1)

            )

        for match in cross_matches:

            matching.append(

                match.score / 100

            )

        q = sum(quality) / len(quality)

        c = sum(classifier) / len(classifier)

        e = sum(extraction) / len(extraction)

        m = (

            sum(matching) / len(matching)

            if matching

            else 1

        )

        score = (

            q * self.quality_weight

            + c * self.classifier_weight

            + e * self.extraction_weight

            + m * self.matching_weight

        )

        return round(

            score * 100,

            2,

        )