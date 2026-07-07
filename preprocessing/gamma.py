import cv2
import numpy as np


class GammaCorrection:

    def apply(
        self,
        image,
        brightness,
    ):

        mean = brightness["mean"]

        if mean < 40:

            gamma = 2.2

        elif mean < 70:

            gamma = 1.8

        elif mean < 100:

            gamma = 1.4

        else:

            gamma = 1.2

        inverse = 1 / gamma

        table = np.array(

            [

                ((i / 255.0) ** inverse) * 255

                for i in range(256)

            ]

        ).astype("uint8")

        return cv2.LUT(

            image,

            table,

        )