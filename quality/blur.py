import cv2
import numpy as np


class Blur:
    """
    Multi-metric blur detector.

    Metrics:
        • Laplacian Variance
        • Tenengrad Gradient Energy
        • FFT High Frequency Ratio

    Final Score:
        40% Laplacian
        40% Tenengrad
        20% FFT

    Returns a normalized score (0-100).
    """

    def __init__(
        self,
        threshold=60,
    ):
        self.threshold = threshold

    # ---------------------------------------------------------
    # Laplacian Variance
    # ---------------------------------------------------------

    def laplacian_score(
        self,
        gray,
    ):

        return float(
            cv2.Laplacian(
                gray,
                cv2.CV_64F,
            ).var()
        )

    # ---------------------------------------------------------
    # Tenengrad Gradient Energy
    # ---------------------------------------------------------

    def tenengrad_score(
        self,
        gray,
    ):

        gx = cv2.Sobel(
            gray,
            cv2.CV_64F,
            1,
            0,
            ksize=3,
        )

        gy = cv2.Sobel(
            gray,
            cv2.CV_64F,
            0,
            1,
            ksize=3,
        )

        energy = np.mean(
            gx ** 2 + gy ** 2
        )

        return float(energy)

    # ---------------------------------------------------------
    # FFT High Frequency Ratio
    # ---------------------------------------------------------

    def fft_score(
        self,
        gray,
    ):

        fft = np.fft.fft2(gray)

        fft = np.fft.fftshift(fft)

        magnitude = np.abs(fft)

        h, w = gray.shape

        radius = min(h, w) // 10

        y, x = np.ogrid[:h, :w]

        center_y = h // 2
        center_x = w // 2

        mask = (
            (y - center_y) ** 2
            + (x - center_x) ** 2
        ) > radius ** 2

        high_frequency = magnitude[
            mask
        ].sum()

        total_energy = magnitude.sum()

        return float(
            high_frequency /
            (total_energy + 1e-8)
        )

    # ---------------------------------------------------------
    # Logistic Normalization
    # ---------------------------------------------------------

    def normalize(
        self,
        value,
        midpoint,
    ):

        score = (
            100
            /
            (
                1
                +
                np.exp(
                    -(value - midpoint)
                    / midpoint
                )
            )
        )

        return float(score)

    # ---------------------------------------------------------
    # Analyze
    # ---------------------------------------------------------

    def analyze(
        self,
        gray,
    ):

        laplacian = self.laplacian_score(
            gray
        )

        tenengrad = self.tenengrad_score(
            gray
        )

        fft = self.fft_score(
            gray
        )

        lap_score = self.normalize(
            laplacian,
            120,
        )

        ten_score = self.normalize(
            tenengrad,
            2500,
        )

        fft_score = fft * 100

        final_score = (
            0.4 * lap_score
            +
            0.4 * ten_score
            +
            0.2 * fft_score
        )

        final_score = max(
            0,
            min(
                100,
                final_score,
            ),
        )

        if final_score >= 85:

            severity = "Excellent"

        elif final_score >= 70:

            severity = "Acceptable"

        elif final_score >= 50:

            severity = "Marginal"

        else:

            severity = "Blurry"

        return {

            "score": round(
                final_score,
                2,
            ),

            "blurry": bool(
                final_score
                <
                self.threshold
            ),

            "severity": severity,

            "metrics": {

                "laplacian": round(
                    laplacian,
                    2,
                ),

                "tenengrad": round(
                    tenengrad,
                    2,
                ),

                "fft": round(
                    fft_score,
                    2,
                ),
            },
        }