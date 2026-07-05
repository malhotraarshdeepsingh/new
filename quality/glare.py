import cv2
import numpy as np


class Glare:

    def __init__(
        self,
        bright_threshold=220,
        glare_percentage=2.0,
    ):
        self.bright_threshold = bright_threshold
        self.glare_percentage = glare_percentage

    def analyze(
        self,
        image,
    ):

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY,
        )

        h, w = gray.shape

        margin = 0.05

        gray = gray[
            int(h * margin):int(h * (1 - margin)),
            int(w * margin):int(w * (1 - margin)),
        ]

        blurred = cv2.GaussianBlur(
            gray,
            (25, 25),
            0,
        )

        ratio = gray.astype(np.float32) / (
            blurred.astype(np.float32) + 1e-6
        )

        no_text = gray.copy()

        no_text[ratio <= 0.99] = 0

        background_pixels = no_text > 20

        if np.any(background_pixels):

            background_mean = np.mean(
                no_text[background_pixels]
            )

            no_text[~background_pixels] = background_mean

        else:

            background_mean = float(
                gray.mean()
            )

        no_bright = no_text.copy()

        mask = (
            no_bright > self.bright_threshold
        ).astype(np.uint8)

        num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(mask)

        clean_mask = np.zeros_like(mask)

        MIN_AREA = 1500

        for i in range(1, num_labels):

            area = stats[i, cv2.CC_STAT_AREA]

            if area >= MIN_AREA:

                clean_mask[labels == i] = 1

        mask = clean_mask.astype(bool)

        if np.any(~mask):

            no_bright[mask] = np.mean(
                no_bright[~mask]
            )

        background_std = float(
            no_bright.std()
        )

        bright_pixels = int(mask.sum())

        bright_percentage = (
            bright_pixels
            / gray.size
            * 100
        )

        glare = (
            background_mean < 200
            and bright_percentage
            > self.glare_percentage
        )

        return {

            "present": bool(glare),

            "bright_pixels": bright_pixels,

            "bright_percentage": round(
                float(bright_percentage),
                2,
            ),

            "background_mean": round(
                float(background_mean),
                2,
            ),

            "background_std": round(
                background_std,
                2,
            ),
        }