class Report:

    def clamp(
        self,
        value,
        low,
        high,
    ):

        return max(
            low,
            min(
                value,
                high,
            ),
        )

    def generate(
        self,
        results,
    ):

        score = 100.0

        recommendations = []

        # --------------------------------------------------
        # Blur
        # --------------------------------------------------

        blur = results["blur"]

        if blur["blurry"]:

            deduction = self.clamp(
                (100 - blur["score"]) * 0.25,
                0,
                25,
            )

            score -= deduction

            recommendations.append(
                "Image is blurry. Hold the camera steady and refocus."
            )

        # --------------------------------------------------
        # Brightness
        # --------------------------------------------------

        brightness = results["brightness"]

        if brightness["low"]:

            score -= 10

            recommendations.append(
                "Increase ambient lighting."
            )

        if brightness["overexposed"]:

            score -= 10

            recommendations.append(
                "Reduce exposure or avoid direct light."
            )

        if brightness["histogram_clipping"]["low"]:

            score -= 5

        if brightness["histogram_clipping"]["high"]:

            score -= 5

        # --------------------------------------------------
        # Contrast
        # --------------------------------------------------

        contrast = results["contrast"]

        if contrast["low"]:

            score -= 10

            recommendations.append(
                "Increase contrast or apply CLAHE."
            )

        # --------------------------------------------------
        # Glare
        # --------------------------------------------------

        glare = results["glare"]

        if glare["present"]:

            if glare["severity"] == "High":

                score -= 20

            elif glare["severity"] == "Medium":

                score -= 15

            else:

                score -= 8

            recommendations.append(
                "Retake the image without flash or reflections."
            )

            if glare["blocks_text"]:

                score -= 10

                recommendations.append(
                    "Glare is obscuring document text."
                )

        # --------------------------------------------------
        # Resolution
        # --------------------------------------------------

        resolution = results["resolution"]

        if not resolution["good"]:

            score -= 10

            recommendations.append(
                "Capture a higher resolution image."
            )

        # --------------------------------------------------
        # Skew
        # --------------------------------------------------

        skew = results["skew"]

        if skew["needs_correction"]:

            score -= 8

            recommendations.append(
                "Align the document horizontally before capturing."
            )

        # --------------------------------------------------
        # Perspective
        # --------------------------------------------------

        perspective = results["perspective"]

        if perspective["correctable"]:

            score -= 10

            recommendations.append(
                "Capture the document from directly above."
            )

        # --------------------------------------------------
        # Clamp Score
        # --------------------------------------------------

        score = self.clamp(
            score,
            0,
            100,
        )

        # --------------------------------------------------
        # Quality Grade
        # --------------------------------------------------

        if score >= 90:

            quality = "Excellent"

        elif score >= 75:

            quality = "Good"

        elif score >= 60:

            quality = "Fair"

        else:

            quality = "Poor"

        return {

            "quality": quality,

            "score": round(
                score,
                2,
            ),

            "recommendations": recommendations,
        }