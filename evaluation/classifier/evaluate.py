import csv
import shutil
import time
from pathlib import Path

import cv2
from ultralytics import YOLO

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODEL_PATH = ROOT / "classifier_model"/ "models" / "Id_Classifier.pt"

CLASS_MAPPING = {

    "pan_card_front": "pan",

    "aadhar_back": "aadhaar",
    "aadhar_front": "aadhaar",

    "driving_license_front": "dl",
    "driving_license_back": "dl",

    "passport": "passport",

    "voter_id": "voterid",

}

# ==========================================================
# Configuration
# ==========================================================


DATASET_PATH = ROOT / "datasets"

DOCUMENTS = [
    "aadhaar",
    "dl",
    "passport",
    "pan",
    "voterid",
]

OUTPUT_DIR = Path("evaluation/classifier")

IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".webp",
}

# ==========================================================
# Create folders
# ==========================================================

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

MISCLASSIFIED_DIR = OUTPUT_DIR / "misclassified"

MISCLASSIFIED_DIR.mkdir(
    exist_ok=True,
)

CSV_PATH = OUTPUT_DIR / "results.csv"

# ==========================================================
# Load model
# ==========================================================

print("Loading classifier...")

model = YOLO(MODEL_PATH)

print("Classifier Loaded.\n")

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
    "true_label",
    "predicted_label",
    "confidence",
    "correct",
    "latency_ms",
])

# ==========================================================
# Evaluation
# ==========================================================

total = 0

correct = 0

total_latency = 0

for true_label in DOCUMENTS:

    class_dir = DATASET_PATH / true_label

    if not class_dir.is_dir():
        continue

    true_label = class_dir.name

    print(f"Evaluating: {true_label}")

    for image_path in sorted(class_dir.iterdir()):

        if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
            continue

        image = cv2.imread(str(image_path))

        if image is None:
            print(f"Could not read {image_path.name}")
            continue

        total += 1

        start = time.perf_counter()

        results = model.predict(
            source=image,
            verbose=False,
        )

        latency = (
            time.perf_counter()
            - start
        ) * 1000

        total_latency += latency

        result = results[0]

        raw_prediction = result.names[
            result.probs.top1
        ]

        predicted_label = CLASS_MAPPING.get(
            raw_prediction,
            raw_prediction,
        )

        confidence = float(
            result.probs.top1conf
        )

        is_correct = (
            predicted_label == true_label
        )

        if is_correct:
            correct += 1
        else:

            dst = (
                MISCLASSIFIED_DIR
                / true_label
            )

            dst.mkdir(
                parents=True,
                exist_ok=True,
            )

            shutil.copy2(
                image_path,
                dst / image_path.name,
            )

            with open(
                dst / f"{image_path.stem}.txt",
                "w",
            ) as f:

                f.write(
                    f"Ground Truth : {true_label}\n"
                )

                f.write(
                    f"Prediction   : {predicted_label}\n"
                )

                f.write(
                    f"Confidence   : {confidence:.4f}\n"
                )

                f.write(
                    f"Latency (ms) : {latency:.2f}\n"
                )

        writer.writerow([
            image_path.name,
            true_label,
            predicted_label,
            round(confidence, 4),
            is_correct,
            round(latency, 2),
        ])

csv_file.close()

# ==========================================================
# Summary
# ==========================================================

accuracy = (
    correct
    / max(total, 1)
) * 100

avg_latency = (
    total_latency
    / max(total, 1)
)

print("\n" + "=" * 70)

print("CLASSIFIER EVALUATION COMPLETE")

print("=" * 70)

print(f"Images Evaluated      : {total}")

print(f"Correct Predictions   : {correct}")

print(f"Incorrect Predictions : {total-correct}")

print(f"Accuracy              : {accuracy:.2f}%")

print(f"Average Latency       : {avg_latency:.2f} ms")

print(f"Results CSV           : {CSV_PATH}")

print(f"Misclassified Folder  : {MISCLASSIFIED_DIR}")

print("=" * 70)