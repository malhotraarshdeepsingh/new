import cv2

from quality.blur import Blur
from quality.brightness import Brightness
from quality.contrast import Contrast
from quality.glare import Glare
from quality.resolution import Resolution
from quality.skew import Skew
from quality.perspective import Perspective
from quality.report import Report
from quality.noise import Noise

class QualityAnalyzer:

    def __init__(self):

        self.blur = Blur()

        self.brightness = Brightness()

        self.contrast = Contrast()

        self.glare = Glare()

        self.resolution = Resolution()

        self.skew = Skew()

        self.perspective = Perspective()

        self.report = Report()

        self.noise = Noise()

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

            "skew":
            self.skew.analyze(gray),

            "noise":
            self.noise.analyze(gray), 

            "perspective":
            self.perspective.analyze(gray),
        }

        results.update(

            self.report.generate(
                results
            )

        )

        return results