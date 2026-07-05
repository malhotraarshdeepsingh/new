import cv2
import numpy as np


class Deskew:

    def apply(
        self,
        image,
    ):

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY,
        )

        _, thresh = cv2.threshold(
            gray,
            0,
            255,
            cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU,
        )

        coords = np.column_stack(
            np.where(thresh > 0)
        )

        if len(coords) == 0:
            return image

        angle = cv2.minAreaRect(
            coords
        )[-1]

        if angle < -45:
            angle = 90 + angle

        h, w = image.shape[:2]

        M = cv2.getRotationMatrix2D(
            (w // 2, h // 2),
            angle,
            1.0,
        )

        return cv2.warpAffine(
            image,
            M,
            (w, h),
            flags=cv2.INTER_CUBIC,
            borderMode=cv2.BORDER_REPLICATE,
        )