import cv2


class Denoise:

    def __init__(
        self,
        strength=10,
    ):
        self.strength = strength

    def apply(
        self,
        image,
    ):

        return cv2.fastNlMeansDenoisingColored(
            image,
            None,
            self.strength,
            self.strength,
            7,
            21,
        )