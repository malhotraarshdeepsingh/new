from .enums import RecommendationType
from .response import Recommendation


class RecommendationEngine:

    def recommend(

        self,

        quality,

        workflow,

        classifier_low,

    ):

        recommendations = []

        if not quality["passed"]:

            recommendations.append(

                Recommendation(

                    action=RecommendationType.RETAKE_IMAGE,

                    message="Retake the document image under better lighting.",

                )

            )

        if classifier_low:

            recommendations.append(

                Recommendation(

                    action=RecommendationType.RUN_VLM,

                    message="Run Vision Language Model for low-confidence document.",

                )

            )

        for category in workflow["missing_categories"]:

            recommendations.append(

                Recommendation(

                    action=RecommendationType.UPLOAD_DOCUMENT,

                    message=f"Upload one document for '{category['category']}'.",

                    documents=category["accepted_documents"],

                )

            )

        return recommendations