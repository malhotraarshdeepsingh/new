import cv2


class CLAHE:

    def __init__(
        self,
        clip_limit=2.0,
        grid_size=(8, 8),
    ):
        self.clahe = cv2.createCLAHE(
            clipLimit=clip_limit,
            tileGridSize=grid_size,
        )

    def apply(
        self,
        image,
    ):

        lab = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2LAB,
        )

        l, a, b = cv2.split(lab)

        l = self.clahe.apply(l)

        merged = cv2.merge((l, a, b))

        return cv2.cvtColor(
            merged,
            cv2.COLOR_LAB2BGR,
        )