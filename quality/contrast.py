class Contrast:

    def __init__(
        self,
        threshold=30,
    ):
        self.threshold = threshold

    def analyze(
        self,
        gray,
    ):

        score = float(
            gray.std()
        )

        return {

            "score": round(
                score,
                2,
            ),

            "low": score < self.threshold,
        }