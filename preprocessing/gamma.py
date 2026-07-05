import cv2
import numpy as np


class GammaCorrection:

    def __init__(
        self,
        gamma=1.4,
    ):
        self.gamma = gamma

    def apply(
        self,
        image,
    ):

        inverse = 1 / self.gamma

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