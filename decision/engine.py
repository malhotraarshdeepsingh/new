from .confidence import ConfidenceCalculator
from .enums import DecisionStatus
from .matcher import Matcher
from .quality import QualityChecker
from .recommendation import RecommendationEngine
from .response import DecisionResponse
from .workflow import WorkflowChecker


class DecisionEngine:

    def __init__(self):

        self.quality = QualityChecker()

        self.workflow = WorkflowChecker()

        self.matcher = Matcher()

        self.confidence = ConfidenceCalculator()

        self.recommendation = RecommendationEngine()

    def evaluate(

        self,

        workflow,

        documents,

    ):

        quality = self.quality.evaluate(

            documents

        )

        workflow_result = self.workflow.evaluate(

            workflow,

            documents,

        )

        classifier_low = any(

            d.get(

                "classification",

                {},

            ).get(

                "confidence",

                1,

            )

            < 0.75

            for d in documents

        )

        matches = self.matcher.match(

            documents

        )

        confidence = self.confidence.calculate(

            documents,

            matches,

        )

        recommendations = self.recommendation.recommend(

            quality,

            workflow_result,

            classifier_low,

        )

        status = DecisionStatus.ACCEPT

        if not quality["passed"]:

            status = DecisionStatus.RETAKE_IMAGE

        elif classifier_low:

            status = DecisionStatus.USE_VLM

        elif not workflow_result["passed"]:

            status = DecisionStatus.NEED_MORE_DOCUMENTS

        elif any(

            m.score < 85

            for m in matches

        ):

            status = DecisionStatus.MANUAL_REVIEW

        return DecisionResponse(

            status=status,

            workflow=workflow,

            confidence=confidence,

            verified_documents=workflow_result["accepted_documents"],

            missing_documents=[

                item["category"]

                for item in workflow_result["missing_categories"]

            ],

            issues=quality["issues"],

            warnings=quality["warnings"],

            recommendations=recommendations,

            cross_matches=matches,

        )