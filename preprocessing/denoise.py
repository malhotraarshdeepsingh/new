import cv2


class Denoise:

    def apply(
        self,
        image,
        noise,
    ):

        sigma = noise["sigma"]

        if sigma < 10:

            strength = 5

        elif sigma < 20:

            strength = 8

        elif sigma < 30:

            strength = 12

        else:

            strength = 18

        return cv2.fastNlMeansDenoisingColored(

            image,

            None,

            strength,

            strength,

            7,

            21,

        )