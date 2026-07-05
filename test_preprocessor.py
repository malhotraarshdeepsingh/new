from pathlib import Path
import cv2
import json

from quality.analyzer import QualityAnalyzer
from preprocessing.preprocessor import Preprocessor

INPUT_FOLDER = Path("samples")
OUTPUT_FOLDER = Path("preprocessed")

OUTPUT_FOLDER.mkdir(exist_ok=True)

quality = QualityAnalyzer()
preprocessor = Preprocessor()

count = 0

for image_path in INPUT_FOLDER.iterdir():

    if image_path.suffix.lower() not in [
        ".jpg",
        ".jpeg",
        ".png",
        ".webp",
    ]:
        continue

    count += 1

    print("=" * 80)
    print(f"[{count}] {image_path.name}")

    report = quality.analyze(str(image_path))

    print(json.dumps(report, indent=4))

    processed = preprocessor.process(
        str(image_path),
        report,
    )

    output_image = OUTPUT_FOLDER / image_path.name

    cv2.imwrite(
        str(output_image),
        processed,
    )

    report_file = OUTPUT_FOLDER / f"{image_path.stem}.json"

    with open(
        report_file,
        "w",
        encoding="utf-8",
    ) as f:

        json.dump(
            report,
            f,
            indent=4,
        )

print("\nFinished Testing.")