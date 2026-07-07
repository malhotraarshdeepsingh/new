VALID_LANGUAGES = {
    "english",
    "hindi",
    "bilingual",
    "other",
}


class LanguageValidator:

    def __call__(self, data: dict):

        language = (
            data["language"]
            .strip()
            .lower()
        )

        if language not in VALID_LANGUAGES:
            language = "other"

        confidence = float(
            data["confidence"]
        )

        confidence = max(
            0.0,
            min(
                confidence,
                1.0,
            ),
        )

        return {
            "language": language,
            "confidence": confidence,
        }