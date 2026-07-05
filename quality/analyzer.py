import cv2

from quality.blur import Blur
from quality.brightness import Brightness
from quality.contrast import Contrast
from quality.glare import Glare
from quality.resolution import Resolution
from quality.report import Report


class QualityAnalyzer:

    def __init__(self):

        self.blur = Blur()

        self.brightness = Brightness()

        self.contrast = Contrast()

        self.glare = Glare()

        self.resolution = Resolution()

        self.report = Report()

    def analyze(
        self,
        image_path,
    ):

        image = cv2.imread(
            image_path
        )

        if image is None:

            raise ValueError(
                image_path
            )

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY,
        )

        results = {

            "blur":
            self.blur.analyze(gray),

            "brightness":
            self.brightness.analyze(gray),

            "contrast":
            self.contrast.analyze(gray),

            "glare":
            self.glare.analyze(image),

            "resolution":
            self.resolution.analyze(image),
        }

        results.update(

            self.report.generate(
                results
            )

        )

        return results