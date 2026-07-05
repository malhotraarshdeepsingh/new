from difflib import SequenceMatcher


class Matcher:

    @staticmethod
    def similarity(a, b):

        if not a or not b:

            return 0

        return SequenceMatcher(
            None,
            str(a).lower(),
            str(b).lower(),
        ).ratio()

    def compare(self, doc1, doc2):

        results = {}

        fields = [

            "name",
            "dob",
            "address",
            "pan",
            "gstin",
            "company_name",

        ]

        for field in fields:

            if field not in doc1:
                continue

            if field not in doc2:
                continue

            results[field] = round(

                self.similarity(

                    doc1[field],
                    doc2[field],

                ),

                2,

            )

        return results