from pathlib import Path
import json

from quality.analyzer import QualityAnalyzer

analyzer = QualityAnalyzer()

folder = Path("samples")      # Change this to your image folder

count = 0

for image in folder.iterdir():

    if image.suffix.lower() not in [
        ".jpg",
        ".jpeg",
        ".png",
        ".webp",
    ]:
        continue

    count += 1

    print("=" * 80)
    print(f"[{count}] {image.name}")

    try:

        result = analyzer.analyze(str(image))

        print(
            json.dumps(
                result,
                indent=4,
            )
        )

    except Exception as e:

        print(e)

    if count >= 20:
        break