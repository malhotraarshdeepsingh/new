import csv
import json
import time
from pathlib import Path

import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from hf_extractor.hf_extractor import HFExtractor

# ==========================================================
# Configuration
# ==========================================================

ROOT = Path(__file__).resolve().parents[2]

DATASET_PATH = ROOT / "datasets"

OUTPUT_DIR = ROOT / "evaluation" / "hf_extractor"

PREDICTIONS_DIR = OUTPUT_DIR / "predictions"

CSV_PATH = OUTPUT_DIR / "predictions.csv"

IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".webp",
}

DOCUMENTS = [
    "aadhaar",
    "dl",
    "passport",
    "pan",
    "voterid",
]

# ==========================================================
# Create folders
# ==========================================================

PREDICTIONS_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

# ==========================================================
# HF Extractor
# ==========================================================

extractor = HFExtractor(
    save_json=False,
    verbose=False,
)

# ==========================================================
# CSV
# ==========================================================

csv_file = open(
    CSV_PATH,
    "w",
    newline="",
    encoding="utf-8",
)

writer = csv.writer(csv_file)

writer.writerow([
    "filename",
    "document_type",
    "latency_ms",
    "status",
])

# ==========================================================
# Generate Predictions
# ==========================================================

total = 0

success = 0

failed = 0

total_latency = 0

MAX_SUCCESSFUL_PER_DOCUMENT = 20

for document in DOCUMENTS:

    document_folder = DATASET_PATH / document

    if not document_folder.exists():
        print(f"Skipping {document}")
        continue

    print(f"\nProcessing {document}")

    prediction_folder = PREDICTIONS_DIR / document
    prediction_folder.mkdir(parents=True, exist_ok=True)

    # ✅ RESET HERE (THIS IS THE FIX)
    successful_for_document = 0

    for image_path in sorted(document_folder.iterdir()):

        if successful_for_document >= MAX_SUCCESSFUL_PER_DOCUMENT:
            print(f"Reached 20 for {document}")
            break

        if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
            continue

        total += 1

        output_json = prediction_folder / (image_path.stem + ".json")

        start = time.perf_counter()

        try:
            result = extractor.extract(
                image_path=str(image_path),
                output_json=str(output_json),
            )

            latency = (time.perf_counter() - start) * 1000
            total_latency += latency

            with open(output_json, "w", encoding="utf-8") as f:
                json.dump(result, f, indent=4, ensure_ascii=False)

            writer.writerow([
                image_path.name,
                document,
                round(latency, 2),
                "Success",
            ])

            success += 1
            successful_for_document += 1   # ✅ COUNT ONLY SUCCESS

        except Exception as e:

            failed += 1

            writer.writerow([
                image_path.name,
                document,
                0,
                f"Failed: {e}",
            ])

            print(f"Failed: {image_path.name}")

csv_file.close()

# ==========================================================
# Summary
# ==========================================================

avg_latency = (
    total_latency / max(success, 1)
)

print("\n" + "=" * 70)

print("HF EXTRACTION COMPLETE")

print("=" * 70)

print(f"Images Processed : {total}")

print(f"Successful       : {success}")

print(f"Failed           : {failed}")

print(f"Average Latency  : {avg_latency:.2f} ms")

print(f"Predictions      : {PREDICTIONS_DIR}")

print(f"CSV Log          : {CSV_PATH}")

print("=" * 70)