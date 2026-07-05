import cv2


class Resize:

    def __init__(
        self,
        min_width: int = 1200,
    ):
        self.min_width = min_width

    def apply(
        self,
        image,
    ):

        height, width = image.shape[:2]

        if width >= self.min_width:
            return image

        scale = self.min_width / width

        new_width = int(width * scale)
        new_height = int(height * scale)

        return cv2.resize(
            image,
            (new_width, new_height),
            interpolation=cv2.INTER_CUBIC,
        )