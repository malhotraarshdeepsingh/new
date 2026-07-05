class Resolution:

    def analyze(
        self,
        image,
    ):

        height, width = image.shape[:2]

        return {

            "width": width,

            "height": height,

            "good": (
                width >= 1000
                and height >= 700
            ),
        }