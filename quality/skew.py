import cv2
import numpy as np


class Skew:

    def __init__(
        self,
        threshold=25.0,
    ):

        self.threshold = threshold

    def analyze(
        self,
        gray,
    ):

        edges = cv2.Canny(
            gray,
            50,
            150,
            apertureSize=3,
        )

        lines = cv2.HoughLinesP(
            edges,
            1,
            np.pi / 180,
            threshold=100,
            minLineLength=100,
            maxLineGap=10,
        )

        if lines is None:

            return {

                "angle": 0.0,

                "needs_correction": False,

                "confidence": 0.0,
            }

        angles = []

        for line in lines:

            x1, y1, x2, y2 = line[0]

            angle = np.degrees(

                np.arctan2(

                    y2 - y1,

                    x2 - x1,

                )

            )

            if -45 <= angle <= 45:

                angles.append(angle)

        if not angles:

            return {

                "angle": 0.0,

                "needs_correction": False,

                "confidence": 0.0,
            }

        average = float(

            np.median(angles)

        )

        confidence = min(

            len(angles) / 50,

            1.0,

        )

        return {

            "angle": round(
                average,
                15,
            ),

            "needs_correction": abs(
                average
            ) > self.threshold,

            "confidence": round(
                confidence,
                15,
            ),
        }