import logging
from pathlib import Path

from ultralytics import YOLO

from vlm.vlm import VisionLLM

ROOT = Path(__file__).resolve().parents[1]

MODEL_PATH = (
    ROOT
    / "classifier_model"
    / "models"
    / "Id_Classifier.pt"
)

CLASS_MAPPING = {

    "pan_card_front": "pan",

    "aadhar_front": "aadhaar",
    "aadhar_back": "aadhaar",

    "driving_license_front": "driving_licence",
    "driving_license_back": "driving_licence",

    "passport": "passport",

    "voter_id": "voter_id",
}


logger = logging.getLogger(__name__)


class Router:

    def __init__(
        self,
        threshold: float = 0.95,
    ):

        self.threshold = threshold

        logger.info(
            "Loading YOLO classifier..."
        )

        self.model = YOLO(
            MODEL_PATH
        )

        logger.info(
            "YOLO classifier loaded."
        )

        self.vlm = VisionLLM()

    def _hf_classifier(
        self,
        image_path,
    ):

        results = self.model.predict(

            source=image_path,

            verbose=False,

        )

        result = results[0]

        raw_prediction = result.names[
            result.probs.top1
        ]

        document_type = CLASS_MAPPING.get(

            raw_prediction,

            raw_prediction,

        )

        confidence = float(
            result.probs.top1conf
        )

        return {

            "success": True,

            "document_type": document_type,

            "confidence": confidence,

            "reason": "YOLO high confidence",

            "source": "hf",
        }

    def _vlm_classifier(
        self,
        image_path,
    ):

        response = self.vlm.ask(

            image_path=image_path,

            task="classification",

        )

        if not response["success"]:

            return {

                "success": False,

                "document_type": "unknown",

                "confidence": 0.0,

                "reason": response.get(
                    "error",
                    "VLM failed",
                ),

                "source": "vlm",
            }

        result = response["result"]

        return {

            "success": True,

            "document_type": result[
                "document_type"
            ],

            "confidence": float(
                result["confidence"]
            ),

            "reason": result["reason"],

            "source": "vlm",
        }

    def classify(
        self,
        image_path,
    ):

        logger.info(
            "=" * 60
        )

        logger.info(
            "DOCUMENT CLASSIFICATION"
        )

        logger.info(
            "=" * 60
        )

        logger.info(
            f"Image : {image_path}"
        )

        logger.info(
            "Running YOLO classifier..."
        )

        hf = self._hf_classifier(
            image_path
        )

        logger.info(
            f"Prediction : {hf['document_type']}"
        )

        logger.info(
            f"Confidence : {hf['confidence']:.4f}"
        )

        if hf["confidence"] >= self.threshold:

            logger.info(
                "High confidence prediction."
            )

            logger.info(
                "Using YOLO classification."
            )

            logger.info(
                "=" * 60
            )

            return hf

        logger.warning(
            "Confidence below threshold."
        )

        logger.info(
            "Switching to Vision LLM..."
        )

        vlm = self._vlm_classifier(
            image_path
        )

        if vlm["success"]:

            logger.info(
                f"VLM Prediction : {vlm['document_type']}"
            )

            logger.info(
                f"Confidence : {vlm['confidence']:.4f}"
            )

        else:

            logger.error(
                "Vision LLM failed."
            )

        logger.info(
            "=" * 60
        )

        return vlm