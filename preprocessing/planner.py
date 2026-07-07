class PreprocessingPlanner:

    def create_plan(
        self,
        quality,
    ):

        plan = []

        # ---------------------------------------
        # Geometry
        # ---------------------------------------

        if quality["perspective"]["correctable"]:

            plan.append(
                "perspective"
            )

        if quality["skew"]["needs_correction"]:

            plan.append(
                "deskew"
            )

        # ---------------------------------------
        # Resolution
        # ---------------------------------------

        if not quality["resolution"]["good"]:

            plan.append(
                "resize"
            )

        # ---------------------------------------
        # Brightness
        # ---------------------------------------

        if quality["brightness"]["low"]:

            plan.append(
                "gamma"
            )

        elif quality["brightness"]["overexposed"]:

            plan.append(
                "brightness_reduce"
            )

        # ---------------------------------------
        # Contrast
        # ---------------------------------------

        if quality["contrast"]["low"]:

            plan.append(
                "clahe"
            )

        # ---------------------------------------
        # Blur
        # ---------------------------------------

        if (

            quality["blur"]["blurry"]

            and

            quality["blur"]["score"] > 20

        ):

            plan.append(
                "sharpen"
            )

        # ---------------------------------------
        # Noise
        # ---------------------------------------

        if quality["noise"]["high"]:

            plan.append(
                "denoise"
            )

        return plan