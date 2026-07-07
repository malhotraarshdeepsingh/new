import cv2
import numpy as np


class Sharpen:

    def apply(
        self,
        image,
        blur,
    ):

        score = blur["score"]

        if score < 15:

            return image

        if score < 35:

            kernel = np.array(

                [

                    [-1,-1,-1],

                    [-1,9,-1],

                    [-1,-1,-1],

                ]

            )

        else:

            kernel = np.array(

                [

                    [0,-1,0],

                    [-1,5,-1],

                    [0,-1,0],

                ]

            )

        return cv2.filter2D(

            image,

            -1,

            kernel,

        )