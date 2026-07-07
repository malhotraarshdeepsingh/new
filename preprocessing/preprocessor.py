import cv2

from preprocessing.planner import PreprocessingPlanner
from preprocessing.resize import Resize
from preprocessing.clahe import CLAHE
from preprocessing.denoise import Denoise
from preprocessing.sharpen import Sharpen
from preprocessing.gamma import GammaCorrection
from preprocessing.deskew import Deskew


class Preprocessor:

    def __init__(self):

        self.planner = PreprocessingPlanner()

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

        if image is None:

            raise ValueError(image_path)

        plan = self.planner.create_plan(

            quality

        )

        for step in plan:

            if step == "deskew":

                image = self.deskew.apply(image)

            elif step == "resize":

                image = self.resize.apply(image)

            elif step == "gamma":

                image = self.gamma.apply(

                    image,

                    quality["brightness"],

                )

            elif step == "clahe":

                image = self.clahe.apply(

                    image,

                    quality["contrast"],

                )

            elif step == "denoise":

                image = self.denoise.apply(

                    image,

                    quality["noise"],

                )

            elif step == "sharpen":

                image = self.sharpen.apply(

                    image,

                    quality["blur"],

                )

        return {
            "image": image,
            "plan": plan,
            "steps_applied": plan,
        }