import cv2

from preprocessing.resize import Resize
from preprocessing.clahe import CLAHE
from preprocessing.denoise import Denoise
from preprocessing.sharpen import Sharpen
from preprocessing.gamma import GammaCorrection
from preprocessing.deskew import Deskew


class Preprocessor:

    def __init__(self):

        self.resize = Resize()

        self.clahe = CLAHE()

        self.denoise = Denoise()

        self.sharpen = Sharpen()

        self.gamma = GammaCorrection()

        self.deskew = Deskew()

    def process(
        self,
        image_path,
        quality,
    ):

        image = cv2.imread(image_path)

        if quality["blur"]["blurry"]:
            image = self.sharpen.apply(image)

        if quality["contrast"]["low"]:
            image = self.clahe.apply(image)

        if quality["brightness"]["low"]:
            image = self.gamma.apply(image)

        image = self.denoise.apply(image)

        image = self.resize.apply(image)

        return image