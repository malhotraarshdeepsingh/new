import cv2
import numpy as np


class Brightness:

    def __init__(
        self,
        low=60,
        high=190,
        dark_threshold=40,
        bright_threshold=240,
    ):

        self.low = low
        self.high = high

        self.dark_threshold = dark_threshold
        self.bright_threshold = bright_threshold

    def analyze(
        self,
        gray,
    ):

        mean = float(
            np.mean(gray)
        )

        histogram = cv2.calcHist(
            [gray],
            [0],
            None,
            [256],
            [0, 256],
        ).flatten()

        total_pixels = gray.size

        under_pixels = histogram[
            :self.dark_threshold
        ].sum()

        over_pixels = histogram[
            self.bright_threshold:
        ].sum()

        under_percentage = (
            under_pixels
            / total_pixels
            * 100
        )

        over_percentage = (
            over_pixels
            / total_pixels
            * 100
        )

        non_zero = np.where(
            histogram > 0
        )[0]

        if len(non_zero):

            dynamic_range = int(
                non_zero[-1]
                - non_zero[0]
            )

        else:

            dynamic_range = 0

        clipped_low = (
            under_percentage > 2
        )

        clipped_high = (
            over_percentage > 2
        )

        return {

            "score": round(
                mean,
                2,
            ),

            "mean": round(
                mean,
                2,
            ),

            "low": bool(
                mean < self.low
            ),

            "overexposed": bool(
                mean > self.high
            ),

            "underexposed_pixels": round(
                under_percentage,
                2,
            ),

            "overexposed_pixels": round(
                over_percentage,
                2,
            ),

            "dynamic_range": dynamic_range,

            "histogram_clipping": {

                "low": clipped_low,

                "high": clipped_high,

            },

        }