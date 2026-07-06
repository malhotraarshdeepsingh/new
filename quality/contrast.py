import cv2
import numpy as np


class Contrast:

    def __init__(
        self,
        threshold=35,
        block_size=32,
    ):

        self.threshold = threshold

        self.block_size = block_size

    # ---------------------------------------------------------
    # RMS Contrast
    # ---------------------------------------------------------

    def rms_contrast(
        self,
        gray,
    ):

        return float(
            np.std(
                gray.astype(
                    np.float32
                )
            )
        )

    # ---------------------------------------------------------
    # Local Contrast
    # ---------------------------------------------------------

    def local_contrast(
        self,
        gray,
    ):

        h, w = gray.shape

        values = []

        for y in range(
            0,
            h,
            self.block_size,
        ):

            for x in range(
                0,
                w,
                self.block_size,
            ):

                block = gray[
                    y:y + self.block_size,
                    x:x + self.block_size,
                ]

                if block.size:

                    values.append(
                        np.std(
                            block.astype(
                                np.float32
                            )
                        )
                    )

        if not values:

            return 0.0

        return float(
            np.mean(values)
        )

    # ---------------------------------------------------------
    # Dynamic Range
    # ---------------------------------------------------------

    def dynamic_range(
        self,
        gray,
    ):

        p1 = np.percentile(
            gray,
            1,
        )

        p99 = np.percentile(
            gray,
            99,
        )

        return float(
            p99 - p1
        )

    # ---------------------------------------------------------
    # Analyze
    # ---------------------------------------------------------

    def analyze(
        self,
        gray,
    ):

        rms = self.rms_contrast(
            gray
        )

        local = self.local_contrast(
            gray
        )

        dynamic = self.dynamic_range(
            gray
        )

        score = (
            0.4 * rms
            +
            0.4 * local
            +
            0.2 * (
                dynamic / 2.55
            )
        )

        score = max(
            0,
            min(
                100,
                score,
            ),
        )

        if score >= 75:

            quality = "Excellent"

        elif score >= 55:

            quality = "Good"

        elif score >= 35:

            quality = "Marginal"

        else:

            quality = "Poor"

        return {

            "score": round(
                score,
                2,
            ),

            "low": bool(
                score < self.threshold
            ),

            "quality": quality,

            "metrics": {

                "rms": round(
                    rms,
                    2,
                ),

                "local": round(
                    local,
                    2,
                ),

                "dynamic_range": round(
                    dynamic,
                    2,
                ),

            },

        }