class Resolution:

    def __init__(
        self,
        min_width=1000,
        min_height=700,
    ):

        self.min_width = min_width
        self.min_height = min_height

    def dpi_estimate(
        self,
        width,
        height,
    ):
        """
        Approximate resolution quality.

        Uploaded images rarely contain reliable DPI metadata,
        so this is based on total pixel count.
        """

        pixels = width * height

        if pixels >= 12_000_000:

            return "Very High"

        elif pixels >= 5_000_000:

            return "High"

        elif pixels >= 1_500_000:

            return "Medium"

        else:

            return "Low"

    def analyze(
        self,
        image,
    ):

        height, width = image.shape[:2]

        megapixels = (
            width * height
        ) / 1_000_000

        aspect_ratio = round(
            width / height,
            3,
        )

        dpi = self.dpi_estimate(
            width,
            height,
        )

        good = (
            width >= self.min_width
            and height >= self.min_height
        )

        return {

            "width": width,

            "height": height,

            "megapixels": round(
                megapixels,
                2,
            ),

            "aspect_ratio": aspect_ratio,

            "dpi_estimate": dpi,

            "good": good,
        }