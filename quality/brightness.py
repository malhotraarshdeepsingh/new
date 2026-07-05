class Brightness:

    def __init__(
        self,
        low=50,
        high=220,
    ):
        self.low = low
        self.high = high

    def analyze(
        self,
        gray,
    ):

        score = float(
            gray.mean()
        )

        return {

            "score": round(
                score,
                2,
            ),

            "low": score < self.low,

            "overexposed": score > self.high,
        }