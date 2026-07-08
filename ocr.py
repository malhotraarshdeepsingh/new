import json
from pathlib import Path

import cv2
import numpy as np
from paddleocr import PaddleOCR


class OCR:

    def __init__(
        self,
        language: str = "en",
        use_angle_cls: bool = True,
    ):

        self.language = language

        self.ocr = PaddleOCR(
            use_angle_cls=use_angle_cls,
            lang=language,
        )

    def extract(
        self,
        image_path: str,
        save_json: bool = True,
        save_visualization: bool = True,
        save_crops: bool = False,
        output_dir: str = "outputs",
    ):

        image_path = Path(image_path)

        image = cv2.imread(str(image_path))

        if image is None:

            raise FileNotFoundError(image_path)

        result = self.ocr.ocr(str(image_path))

        output = {

            "file": image_path.name,

            "language": self.language,

            "raw_text": "",

            "average_confidence": 0,

            "lines": [],

            "words": [],

            "json_path": None,

            "visualization_path": None,

        }

        confidences = []

        texts = []

        crop_dir = Path(output_dir) / "crops"

        vis_dir = Path(output_dir) / "visualizations"

        json_dir = Path(output_dir) / "json"

        crop_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        vis_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        json_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        visual = image.copy()

        if result and result[0]:

            for idx, line in enumerate(result[0]):

                box = np.array(
                    line[0],
                    dtype=np.int32,
                )

                text = line[1][0]

                confidence = float(
                    line[1][1]
                )

                confidences.append(
                    confidence
                )

                texts.append(
                    text
                )

                item = {

                    "text": text,

                    "confidence": round(
                        confidence,
                        4,
                    ),

                    "box": box.tolist(),

                }

                if save_crops:

                    x, y, w, h = cv2.boundingRect(
                        box
                    )

                    crop = image[
                        y:y + h,
                        x:x + w,
                    ]

                    crop_name = (

                        f"{image_path.stem}"

                        f"_word_{idx}.jpg"

                    )

                    crop_path = (

                        crop_dir
                        / crop_name
                    )

                    cv2.imwrite(
                        str(crop_path),
                        crop,
                    )

                    item["crop"] = str(
                        crop_path
                    )

                output["words"].append(
                    item
                )

                output["lines"].append(
                    item
                )

                pts = box.reshape(
                    (-1, 1, 2)
                )

                cv2.polylines(

                    visual,

                    [pts],

                    True,

                    (0, 255, 0),

                    2,

                )

                cv2.putText(

                    visual,

                    text,

                    tuple(box[0]),

                    cv2.FONT_HERSHEY_SIMPLEX,

                    0.55,

                    (255, 0, 0),

                    2,

                )

        output["raw_text"] = "\n".join(
            texts
        )

        if confidences:

            output[
                "average_confidence"
            ] = round(

                sum(confidences)
                / len(confidences),

                4,

            )

        if save_json:

            json_path = (

                json_dir

                / f"{image_path.stem}.json"

            )

            with open(

                json_path,

                "w",

                encoding="utf-8",

            ) as f:

                json.dump(

                    output,

                    f,

                    indent=4,

                    ensure_ascii=False,

                )

            output["json_path"] = str(json_path)

        if save_visualization:

            vis_path = (

                vis_dir

                / f"{image_path.stem}.jpg"

            )

            cv2.imwrite(

                str(vis_path),

                visual,

            )

            output["visualization_path"] = str(vis_path)

        return output


if __name__ == "__main__":

    folder = Path(
        "dataset"
    )

    ocr = OCR(
        language="en"
    )

    for image in folder.iterdir():

        if image.suffix.lower() not in [

            ".jpg",

            ".jpeg",

            ".png",

        ]:

            continue

        print("=" * 80)

        print(image.name)

        result = ocr.extract(

            image,

            save_json=True,

            save_visualization=True,

            save_crops=False,

        )

        print(

            "Confidence :",

            result[
                "average_confidence"
            ],

        )

        print(

            "Words :",

            len(

                result["words"]

            ),

        )

        print(

            result["raw_text"][:500]

        )