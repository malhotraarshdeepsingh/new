import cv2


class CLAHE:

    def apply(
        self,
        image,
        contrast,
    ):

        score = contrast["score"]

        if score < 20:

            clip = 4.0

        elif score < 35:

            clip = 3.0

        elif score < 50:

            clip = 2.5

        else:

            clip = 2.0

        clahe = cv2.createCLAHE(

            clipLimit=clip,

            tileGridSize=(8, 8),

        )

        lab = cv2.cvtColor(

            image,

            cv2.COLOR_BGR2LAB,

        )

        l, a, b = cv2.split(lab)

        l = clahe.apply(l)

        merged = cv2.merge((l, a, b))

        return cv2.cvtColor(

            merged,

            cv2.COLOR_LAB2BGR,

        )