import cv2


class Blur:

    def __init__(
        self,
        threshold=80,
    ):
        self.threshold = threshold

    def analyze(
        self,
        gray,
    ):

        score = cv2.Laplacian(
            gray,
            cv2.CV_64F,
        ).var()

        return {

            "score": round(
                float(score),
                2,
            ),

            "blurry": bool(
                score < self.threshold
            ),
        }