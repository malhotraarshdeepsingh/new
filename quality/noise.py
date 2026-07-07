import cv2
import numpy as np


class Noise:
    """
    Estimate image noise using Laplacian residuals.

    The image is first smoothed using a Gaussian filter.
    The difference between the original image and the smoothed
    image approximates high-frequency noise.

    Returns a normalized score (0-100).
    """

    def __init__(
        self,
        threshold=25,
    ):

        self.threshold = threshold

    # ---------------------------------------------------------
    # Estimate Noise
    # ---------------------------------------------------------

    def analyze(
        self,
        gray,
    ):

        blurred = cv2.GaussianBlur(
            gray,
            (5, 5),
            0,
        )

        residual = cv2.absdiff(
            gray,
            blurred,
        )

        sigma = float(
            residual.std()
        )

        score = min(
            sigma * 3,
            100,
        )

        if score >= 60:

            severity = "High"

        elif score >= 35:

            severity = "Medium"

        elif score >= self.threshold:

            severity = "Low"

        else:

            severity = "Minimal"

        return {

            "score": round(
                score,
                2,
            ),

            "high": bool(
                score >= self.threshold
            ),

            "severity": severity,

            "sigma": round(
                sigma,
                2,
            ),

        }