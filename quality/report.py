class Report:

    def generate(
        self,
        results,
    ):

        score = 100

        recommendations = []

        blur_score = results["blur"]["score"]

        if blur_score < 80:

            score -= (80 - blur_score)/4

            recommendations.append(
                "Sharpen image."
            )

        if results["contrast"]["low"]:

            score -= 15

            recommendations.append(
                "Apply CLAHE."
            )

        if results["brightness"]["low"]:

            score -= 15

            recommendations.append(
                "Increase brightness."
            )

        if results["brightness"]["overexposed"]:

            score -= 15

            recommendations.append(
                "Reduce exposure."
            )

        if results["glare"]["present"]:

            score -= 20

            recommendations.append(
                "Retake without flash."
            )

        if not results["resolution"]["good"]:

            score -= 10

            recommendations.append(
                "Higher resolution recommended."
            )

        score = max(score, 0)

        if score >= 85:

            quality = "Excellent"

        elif score >= 70:

            quality = "Good"

        elif score >= 50:

            quality = "Fair"

        else:

            quality = "Poor"

        return {

            "quality": quality,

            "score": score,

            "recommendations": recommendations,
        }