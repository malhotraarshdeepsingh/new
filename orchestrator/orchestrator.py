import logging
import tempfile
import time
import uuid
from pathlib import Path

import cv2

from quality.analyzer import QualityAnalyzer
from preprocessing.preprocessor import Preprocessor
from orchestrator.router import Router
from ocr import OCR
from extractor.extractor import DocumentExtractor
from decision.engine import DecisionEngine


logger = logging.getLogger(__name__)


class Orchestrator:

    def __init__(
        self,
    ):

        logger.info("=" * 70)
        logger.info("Initializing Orchestrator")
        logger.info("=" * 70)

        self.quality = QualityAnalyzer()

        self.preprocessor = Preprocessor()

        self.router = Router()

        self.ocr = OCR()

        self.extractor = DocumentExtractor()

        self.decision_engine = DecisionEngine()

        logger.info("✓ Quality Analyzer Loaded")
        logger.info("✓ Preprocessor Loaded")
        logger.info("✓ Router Loaded")
        logger.info("✓ OCR Loaded")
        logger.info("✓ Document Extractor Loaded")
        logger.info("✓ Decision Engine Loaded")

        logger.info("=" * 70)
        logger.info("Orchestrator Ready")
        logger.info("=" * 70)

    def _merge_documents(

        self,

        existing,

        new,

    ):
        
        print("=" * 80)
        print("EXISTING")
        print(existing["fields"])

        print()

        print("NEW")
        print(new["fields"])
        print("=" * 80)

        merged = existing.copy()

        # --------------------------------------------------
        # Merge extracted fields
        # --------------------------------------------------

        

        # --------------------------------------------------
        # Merge OCR text with page separators
        # --------------------------------------------------


        merged["pages"].extend(
            new["pages"]
        )

        page_number = len(merged["pages"]) + 1

        merged["ocr"]["raw_text"] += (

            f"\n\n"

            f"{'=' * 20} PAGE {page_number} {'=' * 20}\n\n"

            f"{new['ocr']['raw_text']}"

        )

        # --------------------------------------------------
        # Merge OCR Debug Information
        # --------------------------------------------------

        merged["ocr"]["debug"]["words"].extend(

            new["ocr"]["debug"]["words"]

        )

        merged["ocr"]["debug"]["lines"].extend(

            new["ocr"]["debug"]["lines"]

        )

        merged["ocr"]["words"] = len(

            merged["ocr"]["debug"]["words"]

        )

        merged["ocr"]["lines"] = len(

            merged["ocr"]["debug"]["lines"]

        )

        # --------------------------------------------------
        # Weighted OCR Confidence
        # --------------------------------------------------

        old_words = max(

            existing["ocr"]["words"],

            1,

        )

        new_words = max(

            new["ocr"]["words"],

            1,

        )

        merged["ocr"]["average_confidence"] = round(

            (

                existing["ocr"]["average_confidence"] * old_words

                +

                new["ocr"]["average_confidence"] * new_words

            )

            /

            (old_words + new_words),

            4,

        )

        print("=" * 80)
        print("MERGED")
        print(merged["fields"])
        print("=" * 80)

        return merged

    def _create_case(
        self,
        workflow,
        images,
    ):

        case = {

            "case_id": str(
                uuid.uuid4()
            ),

            "workflow": workflow,

            "status": "processing",

            "documents": {},

            "decision": None,

            "metadata": {

                "total_documents": len(images),

                "processed_documents": 0,

                "failed_documents": 0,

                "processing_time": 0,

                "started_at": time.time(),

            },
        }

        logger.info("=" * 70)
        logger.info("NEW VERIFICATION CASE")
        logger.info("=" * 70)

        logger.info(
            f"Case ID      : {case['case_id']}"
        )

        logger.info(
            f"Workflow     : {workflow.upper()}"
        )

        logger.info(
            f"Documents    : {len(images)}"
        )

        logger.info("=" * 70)

        return case

    def _save_temp_image(
        self,
        image,
    ):

        temp_file = tempfile.NamedTemporaryFile(

            suffix=".jpg",

            delete=False,

        )

        temp_path = temp_file.name

        temp_file.close()

        cv2.imwrite(

            temp_path,

            image,

        )

        logger.info(
            f"Temporary Image Saved : {temp_path}"
        )

        return temp_path
    
    def _process_document(
        self,
        image_path,
        index,
        total,
        progress_callback=None,
    ):

        logger.info("-" * 70)
        logger.info(
            f"Processing Document {index}/{total}"
        )
        logger.info("-" * 70)

        logger.info(
            f"Image : {Path(image_path).name}"
        )

        start = time.time()

        timings = {}

        try:

            # =====================================================
            # Quality Analysis
            # =====================================================

            logger.info("")
            logger.info("[STEP 1] Quality Analysis")

            t = time.time()

            quality = self.quality.analyze(
                image_path
            )

            timings["quality_analysis"] = round(

                time.time() - t,

                2,

            )

            logger.info(
                f"Quality Score : {quality['score']}"
            )

            logger.info(
                f"Quality Grade : {quality['quality']}"
            )

            if quality["recommendations"]:

                logger.info(
                    "Recommendations:"
                )

                for recommendation in quality[
                    "recommendations"
                ]:

                    logger.info(
                        f"  • {recommendation}"
                    )

            if progress_callback:
                
                progress_callback(
                    0
                )

            # =====================================================
            # Preprocessing
            # =====================================================

            logger.info("")
            logger.info(
                "[STEP 2] Image Preprocessing"
            )

            t = time.time()

            preprocessing = self.preprocessor.process(

                image_path=image_path,

                quality=quality,

            )

            timings["preprocessing"] = round(
                time.time() - t,

                2,

            )

            processed_image = preprocessing[
                "image"
            ]

            operations = preprocessing.get(

                "steps_applied",

                [],
            )

            if operations:

                logger.info(
                    "Operations Applied:"
                )

                for operation in operations:

                    logger.info(
                        f"  ✓ {operation}"
                    )

            else:

                logger.info(
                    "No preprocessing required."
                )

            processed_path = self._save_temp_image(

                processed_image

            )

            print("=" * 70)
            print(f"Processed Image : {Path(processed_path).name}")
            print("=" * 70)

            if progress_callback:
                
                progress_callback(
                    1
                )

            # =====================================================
            # Quality Analysis (Processed Image)
            # =====================================================

            logger.info("")
            logger.info("[STEP 2.5] Processed Image Quality")

            t = time.time()

            processed_quality = self.quality.analyze(
                processed_path
            )

            timings["quality_recheck"] = round(

                time.time() - t,

                2,

            )

            logger.info(
                f"Processed Score : {processed_quality['score']}"
            )

            logger.info(
                f"Processed Grade : {processed_quality['quality']}"
            )

            logger.info(
                f"Improvement : "
                f"{processed_quality['score'] - quality['score']:+}"
            )

            # =====================================================
            # Classification
            # =====================================================

            logger.info("")
            logger.info(
                "[STEP 3] Document Classification"
            )

            t = time.time()

            classification = self.router.classify(

                processed_path

            )

            timings["classification"] = round(

                time.time() - t,

                2,

            )

            logger.info(
                f"Document Type : "
                f"{classification['document_type']}"
            )

            logger.info(
                f"Confidence : "
                f"{classification['confidence']:.4f}"
            )

            logger.info(
                f"Source : "
                f"{classification['source'].upper()}"
            )

            if progress_callback:
                
                progress_callback(
                    2
                )

            # =====================================================
            # OCR
            # =====================================================

            logger.info("")
            logger.info("[STEP 4] OCR Extraction")

            t = time.time()

            ocr_result = self.ocr.extract(
                processed_path,
                save_json=True,
                save_visualization=True,
                save_crops=False,
            )

            timings["ocr"] = round(
                time.time() - t,

                2,

            )

            logger.info(
                f"Average Confidence : "
                f"{ocr_result['average_confidence']:.4f}"
            )

            logger.info(
                f"Text Extracted : "
                f"{len(ocr_result['raw_text'])} characters"
            )

            if progress_callback:
                
                progress_callback(
                    3
                )

            # =====================================================
            # Build Document Object
            # =====================================================

            elapsed = round(

                time.time() - start,

                2,

            )

            document = {

                "image_path": image_path,

                "processed_image": processed_path,

                "pages":[{

                    "image_path": image_path,

                    "processed_image": processed_path,

                    "quality": {
                        "original": quality,
                        "processed": processed_quality,
                        "improvement": round(
                            processed_quality["score"] - quality["score"],
                            2,
                        ),
                    },

                    "ocr_confidence": ocr_result["average_confidence"],

                    "ocr": {

                        "text": ocr_result["raw_text"],

                        "confidence": ocr_result["average_confidence"],

                        "words": len(ocr_result["words"]),

                        "lines": len(ocr_result["lines"]),

                    },

                }],

                "document_type": classification[
                    "document_type"
                ],

                "preprocessing": {

                    "operations": operations,

                },

                "classification": classification,

                "processing_time": elapsed,

                "status": "success",

                # Future 
                "ocr": {
                    "raw_text": ocr_result["raw_text"],
                    "average_confidence": ocr_result["average_confidence"
                    ],
                    "lines": len(ocr_result["lines"]),
                    "words": len(ocr_result["words"]),
                    "debug": {
                        "json_path": ocr_result["json_path"],
                        "visualization_path": ocr_result[
                            "visualization_path"
                        ],
                        "words": ocr_result["words"],
                        "lines": ocr_result["lines"],
                    }
                },

                "fields": {},
                "extraction": {
                    "model": None,
                    "time_taken": None,
                    "success": None,
                },
                "validation": None,
                "status": "success",
                "processing_time": elapsed,
                "timings": timings,
            }

            logger.info("")
            logger.info(
                f"✓ Document processed in "
                f"{elapsed}s"
            )

            logger.info("-" * 70)

            return document

        except Exception as e:

            elapsed = round(

                time.time() - start,

                2,

            )

            logger.exception(
                "Document Processing Failed"
            )

            return {

                "image_path": image_path,

                "status": "failed",

                "error": str(e),

                "processing_time": elapsed,

            }
        
    def verify_case(
        self,
        workflow,
        images,
        progress_callback=None,
    ):

        start = time.time()

        case = self._create_case(

            workflow,

            images,

        )

        total = len(images)

        for index, image_path in enumerate(

            images,

            start=1,

        ):

            document = self._process_document(

                image_path=image_path,

                index=index,

                total=total,

                progress_callback=progress_callback,

            )

            print("=" * 60)
            print(document["status"])

            if document["status"] == "success":
                print(document["document_type"])
            else:
                print(document.get("error"))
            print("=" * 60)

            if document["status"] == "success":

                document_type = document[
                    "document_type"
                ]

                if document_type in case["documents"]:

                    print("=" * 70)
                    print("MERGING", document_type)
                    print("=" * 70)

                    logger.info(

                        f"Merging with existing "

                        f"{document_type} document."

                    )

                    case["documents"][document_type] = (

                        self._merge_documents(

                            case["documents"][document_type],

                            document,

                        )

                    )

                    print("=" * 80)
                    print("STORED AFTER MERGE")
                    print(case["documents"][document_type]["fields"])
                    print("=" * 80)

                else:

                    case["documents"][

                        document_type

                    ] = document

                case["metadata"][

                    "processed_documents"

                ] += 1

            else:

                logger.error(

                    f"Failed to process "

                    f"{Path(image_path).name}"

                )

                case["metadata"][

                    "failed_documents"

                ] += 1

        if progress_callback:
            
            progress_callback(
                4
            )

        # ======================================================
        # Future Pipeline
        # ======================================================

        print("=" * 60)
        print("DOCUMENTS STORED:", len(case["documents"]))
        print(case["documents"].keys())
        print("=" * 60)

        # =====================================================
        # Decision Engine
        # =====================================================

        logger.info("")
        logger.info("=" * 70)
        logger.info("Running Decision Engine")
        logger.info("=" * 70)

        documents = list(
            case["documents"].values()
        )

        logger.info("")
        logger.info("=" * 70)
        logger.info("Running Extraction")
        logger.info("=" * 70)

        for document in documents:

            logger.info(
                f"Extracting {document['document_type']}"
            )

            t = time.time()

            extractor_result = self.extractor.extract(

                document_type=document["document_type"],

                ocr_text=document["ocr"]["raw_text"],

            )

            document["timings"]["extraction"] = round(

                time.time() - t,

                2,

            )

            document["fields"] = extractor_result.get(
                "result",
                {},
            )

            document["extraction"] = {

                "success": extractor_result["success"],

                "model": extractor_result["model"],

                "time_taken": extractor_result["time_taken"],

            }

            if extractor_result["success"]:

                logger.info("Extraction Successful")

            else:

                logger.warning("Extraction Failed")

        t = time.time()

        decision = self.decision_engine.evaluate(

            workflow=workflow,

            documents=documents,

        )

        decision_time = round(

            time.time() - t,

            2,

        )

        # =====================================================
        # Aggregate Stage Timings
        # =====================================================

        stage_totals = {
            "quality_analysis": 0.0,
            "preprocessing": 0.0,
            "quality_recheck": 0.0,
            "classification": 0.0,
            "ocr": 0.0,
            "extraction": 0.0,
        }

        for document in case["documents"].values():

            timings = document.get(
                "timings",
                {},
            )

            for stage in stage_totals:

                stage_totals[stage] += timings.get(
                    stage,
                    0.0,
                )

        stage_totals["decision"] = decision_time

        stage_totals["total"] = round(
            time.time() - start,
            2,
        )

        case["metadata"]["timings"] = stage_totals

        case["decision"] = decision.model_dump()

        print("=" * 80)
        print(case["decision"])
        print(type(case["decision"]["confidence"]))
        print(case["decision"]["confidence"])
        print("=" * 80)

        if progress_callback:
            
            progress_callback(
                5
            )

        logger.info(
            f"Status : {decision.status.name}"
        )

        logger.info(
            f"Confidence : {decision.confidence}%"
        )

        logger.info(
            f"Verified Documents : "
            f"{len(decision.verified_documents)}"
        )

        logger.info(
            f"Missing Documents : "
            f"{len(decision.missing_documents)}"
        )

        logger.info(
            f"Recommendations : "
            f"{len(decision.recommendations)}"
        )

        logger.info("=" * 70)

        case["status"] = decision.status.name

        case["metadata"][

            "processing_time"

        ] = round(

            time.time() - start,

            2,

        )

        logger.info("")

        logger.info("=" * 70)

        logger.info(

            "VERIFICATION COMPLETE"

        )

        logger.info("=" * 70)

        logger.info(

            f"Workflow             : "

            f"{workflow.upper()}"

        )

        logger.info(

            f"Documents Uploaded   : "

            f"{case['metadata']['total_documents']}"

        )

        logger.info(
            f"final Decision Status  : "
            f"{case['status']}"
        )

        logger.info(
            f"final Decision Confidence  : "
            f"{decision.confidence}%"
        )

        logger.info(

            f"Documents Processed  : "

            f"{case['metadata']['processed_documents']}"

        )

        logger.info(

            f"Documents Failed     : "

            f"{case['metadata']['failed_documents']}"

        )

        logger.info(

            f"Total Time           : "

            f"{case['metadata']['processing_time']} sec"

        )

        if decision.missing_documents:

            logger.info(
                f"Missing Documents    : "
                f"{len(decision.missing_documents)}"
            )

            for doc in decision.missing_documents:

                logger.info(f"  • {doc}")

        if decision.recommendations:
            
            logger.info(
                f"Recommendations      : "
                f"{len(decision.recommendations)}"
            )

            for rec in decision.recommendations:

                logger.info(f"  • {rec}")

        logger.info("=" * 70)

        return case