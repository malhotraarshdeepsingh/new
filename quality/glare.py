import cv2
import numpy as np


class Glare:

    def __init__(
        self,
        bright_threshold=220,
        glare_percentage=10.0,
        border_margin=0.05,
        min_area=1500,
    ):

        self.bright_threshold = bright_threshold
        self.glare_percentage = glare_percentage
        self.border_margin = border_margin
        self.min_area = min_area

    # ---------------------------------------------------------
    # Remove document borders
    # ---------------------------------------------------------

    def remove_borders(
        self,
        gray,
    ):

        h, w = gray.shape

        m = self.border_margin

        return gray[
            int(h * m):int(h * (1 - m)),
            int(w * m):int(w * (1 - m)),
        ]

    # ---------------------------------------------------------
    # Estimate text regions
    # ---------------------------------------------------------

    def text_mask(
        self,
        gray,
    ):

        thresh = cv2.adaptiveThreshold(
            gray,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY_INV,
            31,
            15,
        )

        kernel = cv2.getStructuringElement(
            cv2.MORPH_RECT,
            (3, 3),
        )

        thresh = cv2.morphologyEx(
            thresh,
            cv2.MORPH_CLOSE,
            kernel,
        )

        return thresh.astype(bool)

    # ---------------------------------------------------------
    # Analyze
    # ---------------------------------------------------------

    def analyze(
        self,
        image,
    ):

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY,
        )

        gray = self.remove_borders(
            gray,
        )

        text = self.text_mask(
            gray,
        )

        blurred = cv2.GaussianBlur(
            gray,
            (25, 25),
            0,
        )

        ratio = (
            gray.astype(np.float32)
            /
            (
                blurred.astype(np.float32)
                + 1e-6
            )
        )

        no_text = gray.copy()

        no_text[
            ratio <= 0.99
        ] = 0

        background_pixels = no_text > 20

        if np.any(background_pixels):

            background_mean = np.mean(
                no_text[
                    background_pixels
                ]
            )

            no_text[
                ~background_pixels
            ] = background_mean

        else:

            background_mean = float(
                gray.mean()
            )

        mask = (
            no_text
            >
            self.bright_threshold
        ).astype(np.uint8)

        num_labels, labels, stats, _ = (
            cv2.connectedComponentsWithStats(
                mask
            )
        )

        clean_mask = np.zeros_like(
            mask
        )

        largest_blob = 0

        for i in range(
            1,
            num_labels,
        ):

            area = stats[
                i,
                cv2.CC_STAT_AREA,
            ]

            if area >= self.min_area:

                clean_mask[
                    labels == i
                ] = 1

                largest_blob = max(
                    largest_blob,
                    area,
                )

        glare_mask = clean_mask.astype(
            bool
        )

        bright_pixels = int(
            glare_mask.sum()
        )

        percentage = (
            bright_pixels
            /
            gray.size
            *
            100
        )

        overlap = np.logical_and(
            glare_mask,
            text,
        )

        overlap_pixels = int(
            overlap.sum()
        )

        blocks_text = (
            overlap_pixels > 500
        )

        glare = (
            percentage
            >
            self.glare_percentage
        )

        if percentage >= 10:

            severity = "High"

        elif percentage >= 5:

            severity = "Medium"

        elif percentage >= 2:

            severity = "Low"

        else:

            severity = "None"

        return {

            "present": bool(
                glare
            ),

            "severity": severity,

            "percentage": round(
                percentage,
                2,
            ),

            "bright_pixels": bright_pixels,

            "largest_blob": int(
                largest_blob
            ),

            "blocks_text": bool(
                blocks_text
            ),

            "text_overlap_pixels": overlap_pixels,

            "background_mean": round(
                float(
                    background_mean
                ),
                2,
            ),

        }