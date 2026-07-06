import csv
import time
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from ocr import OCR

# ==========================================================
# Configuration
# ==========================================================

DATASET_PATH = ROOT / "datasets"

OUTPUT_DIR = ROOT / "evaluation" / "ocr"

SUMMARY_CSV = OUTPUT_DIR / "summary.csv"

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
    "cancelled_cheque",
    "cert_of_incorporation",
    "dl",
]

MAX_SUCCESSFUL_PER_DOCUMENT = 20

# ==========================================================
# Create folders
# ==========================================================

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

# ==========================================================
# OCR
# ==========================================================

ocr = OCR(
    language="en",
    use_angle_cls=True,
)

# ==========================================================
# CSV
# ==========================================================

csv_file = open(
    SUMMARY_CSV,
    "w",
    newline="",
    encoding="utf-8",
)

writer = csv.writer(csv_file)

writer.writerow([
    "filename",
    "document_type",
    "words",
    "average_confidence",
    "latency_ms",
    "status",
])

# ==========================================================
# Statistics
# ==========================================================

total_images = 0
successful = 0
failed = 0
total_latency = 0

# ==========================================================
# Evaluation Loop
# ==========================================================

for document in DOCUMENTS:

    document_folder = DATASET_PATH / document

    if not document_folder.exists():

        print(f"Skipping '{document}' (folder not found)")
        continue

    print("\n" + "=" * 70)
    print(f"Processing: {document}")
    print("=" * 70)

    successful_for_document = 0

    document_output = OUTPUT_DIR / "outputs" / document

    while successful_for_document < MAX_SUCCESSFUL_PER_DOCUMENT:

        image_found = False

        for image_path in sorted(document_folder.iterdir()):

            if successful_for_document >= MAX_SUCCESSFUL_PER_DOCUMENT:
                break

            if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
                continue

            json_file = (
                document_output
                / "json"
                / f"{image_path.stem}.json"
            )

            # Skip already processed images
            if json_file.exists():
                continue

            image_found = True

            total_images += 1

            start = time.perf_counter()

            try:

                result = ocr.extract(

                    image_path=str(image_path),

                    save_json=True,

                    save_visualization=True,

                    save_crops=False,

                    output_dir=str(document_output),

                )

                latency = (
                    time.perf_counter()
                    - start
                ) * 1000

                total_latency += latency

                successful += 1
                successful_for_document += 1

                writer.writerow([
                    image_path.name,
                    document,
                    len(result["words"]),
                    result["average_confidence"],
                    round(latency, 2),
                    "Success",
                ])

                print(
                    f"[{successful_for_document:02d}/{MAX_SUCCESSFUL_PER_DOCUMENT}] "
                    f"{image_path.name} "
                    f"Confidence={result['average_confidence']:.4f} "
                    f"Words={len(result['words'])}"
                )

            except Exception as e:

                failed += 1

                writer.writerow([
                    image_path.name,
                    document,
                    0,
                    0,
                    0,
                    f"Failed: {str(e)}",
                ])

                print(
                    f"Failed: {image_path.name}"
                )

        if not image_found:
            break

# ==========================================================
# Finish
# ==========================================================

csv_file.close()

# ==========================================================
# Statistics
# ==========================================================

import pandas as pd

df = pd.read_csv(SUMMARY_CSV)

successful_df = df[df["status"] == "Success"]

avg_latency = 0
avg_confidence = 0
avg_words = 0
success_rate = 0

if len(successful_df) > 0:

    avg_latency = successful_df[
        "latency_ms"
    ].mean()

    avg_confidence = successful_df[
        "average_confidence"
    ].mean()

    avg_words = successful_df[
        "words"
    ].mean()

success_rate = (
    successful
    / max(total_images, 1)
) * 100

print("\n")
print("=" * 70)
print("OCR EVALUATION COMPLETE")
print("=" * 70)

print(f"Images Processed      : {total_images}")
print(f"Successful           : {successful}")
print(f"Failed               : {failed}")
print(f"Success Rate         : {success_rate:.2f}%")
print(f"Average Confidence   : {avg_confidence:.4f}")
print(f"Average Words/Image  : {avg_words:.2f}")
print(f"Average Latency      : {avg_latency:.2f} ms")

print("\nOutputs")

print(f"Summary CSV          : {SUMMARY_CSV}")

print(f"OCR Outputs          : {OUTPUT_DIR/'outputs'}")

print("=" * 70)