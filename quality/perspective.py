import cv2
import numpy as np


class Perspective:

    def __init__(
        self,
        angle_threshold=8,
    ):

        self.angle_threshold = angle_threshold

    def analyze(
        self,
        gray,
    ):

        blur = cv2.GaussianBlur(
            gray,
            (5, 5),
            0,
        )

        edges = cv2.Canny(
            blur,
            50,
            150,
        )

        contours, _ = cv2.findContours(

            edges,

            cv2.RETR_EXTERNAL,

            cv2.CHAIN_APPROX_SIMPLE,

        )

        if not contours:

            return {

                "perspective_error": 0,

                "correctable": False,
            }

        largest = max(

            contours,

            key=cv2.contourArea,

        )

        epsilon = 0.02 * cv2.arcLength(
            largest,
            True,
        )

        approx = cv2.approxPolyDP(

            largest,

            epsilon,

            True,

        )

        if len(approx) != 4:

            return {

                "perspective_error": 0,

                "correctable": False,
            }

        pts = approx.reshape(
            4,
            2,
        )

        angles = []

        for i in range(4):

            p1 = pts[i]

            p2 = pts[(i + 1) % 4]

            dx = p2[0] - p1[0]

            dy = p2[1] - p1[1]

            angle = abs(

                np.degrees(

                    np.arctan2(

                        dy,

                        dx,

                    )

                )

            )

            angles.append(angle)

        error = np.std(
            angles
        )

        return {

            "perspective_error": round(
                float(error),
                2,
            ),

            "correctable": error
            > self.angle_threshold,
        }