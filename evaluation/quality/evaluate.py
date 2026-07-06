import csv
import time
from pathlib import Path
import sys

import cv2
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from quality.analyzer import QualityAnalyzer

checker = QualityAnalyzer()

# ==========================================================
# Configuration
# ==========================================================

DATASET_DIR = (
    ROOT
    / "evaluation"
    / "quality"
    / "dataset"
)

LABELS_CSV = (
    DATASET_DIR
    / "labels.csv"
)

OUTPUT_DIR = (
    ROOT
    / "evaluation"
    / "quality"
)

RESULTS_CSV = (
    OUTPUT_DIR
    / "results.csv"
)

IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".webp",
}

# ==========================================================
# Load Labels
# ==========================================================

labels = pd.read_csv(
    LABELS_CSV
)

label_lookup = {}

for _, row in labels.iterrows():

    label_lookup[row["filename"]] = {

        "document_type": row["document_type"],

        "augmentation": row["augmentation"],

        "expected_pass": not (bool(row["blur"]) or bool(row["glare"]) or bool(row["tilt"]) or bool(row["brightness_low"]) or bool(row["brightness_high"]) or bool(row["contrast_low"]) or bool(row["resolution_bad"])),

        "expected_quality": row["expected_quality"],

        "expected_score": float(row["expected_score"]),

        "blur": bool(row["blur"]),

        "brightness_low": bool(row["brightness_low"]),

        "brightness_high": bool(row["brightness_high"]),

        "contrast_low": bool(row["contrast_low"]),

        "glare": bool(row["glare"]),

        "resolution_bad": bool(row["resolution_bad"]),

        "tilt": bool(row["tilt"]),

    }

# ==========================================================
# Quality Checker
# ==========================================================


# ==========================================================
# CSV
# ==========================================================

csv_file = open(
    RESULTS_CSV,
    "w",
    newline="",
    encoding="utf-8",
)

writer = csv.writer(
    csv_file
)

writer.writerow([

    "filename",

    "document_type",

    "augmentation",

    "expected_pass",

    "predicted_pass",

    "pass_correct",

    "expected_blur",

    "predicted_blur",

    "blur_correct",

    "expected_glare",

    "predicted_glare",

    "glare_correct",

    "expected_tilt",

    "predicted_tilt",

    "tilt_correct",

    "quality_score",

    "latency_ms",

    "expected_contrast",
    "predicted_contrast",
    "contrast_correct",

    "expected_resolution",
    "predicted_resolution",
    "resolution_correct",
    "quality"

])

# ==========================================================
# Statistics
# ==========================================================

total_images = 0

pass_correct = 0

blur_correct = 0

glare_correct = 0

tilt_correct = 0

total_latency = 0

augmentation_stats = {}

# ==========================================================
# Evaluation
# ==========================================================

for document_dir in sorted(DATASET_DIR.iterdir()):

    if (
        not document_dir.is_dir()
        or document_dir.name == "__pycache__"
    ):
        continue

    document_type = document_dir.name

    print("\n" + "=" * 70)
    print(f"Document : {document_type}")
    print("=" * 70)

    augmentation_stats.setdefault(
        document_type,
        {
            "total": 0,
            "pass": 0,
            "blur": 0,
            "glare": 0,
            "brightness": 0,
            "contrast": 0,
            "resolution": 0,
        },
    )

    for augmentation_dir in sorted(document_dir.iterdir()):

        if not augmentation_dir.is_dir():
            continue

        augmentation = augmentation_dir.name

        for image_path in sorted(
            augmentation_dir.iterdir()
        ):

            if (
                image_path.suffix.lower()
                not in IMAGE_EXTENSIONS
            ):
                continue

            filename = image_path.name

            if filename not in label_lookup:
                continue

            expected = label_lookup[filename]

            total_images += 1

            augmentation_stats[
                document_type
            ]["total"] += 1

            start = time.perf_counter()

            try:

                result = checker.analyze(
                    str(image_path)
                )

                latency = (
                    time.perf_counter()
                    - start
                ) * 1000

                total_latency += latency

                # -----------------------------------
                # Predictions
                # -----------------------------------

                predicted_pass = (
                    result["score"] >= 85
                )

                predicted_blur = result[
                    "blur"
                ]["blurry"]

                predicted_glare = result[
                    "glare"
                ]["present"]

                predicted_brightness = result[
                    "brightness"
                ]["low"]

                predicted_contrast = result[
                    "contrast"
                ]["low"]

                predicted_resolution = (
                    not result[
                        "resolution"
                    ]["good"]
                )

                # -----------------------------------
                # Accuracy
                # -----------------------------------

                pass_ok = (
                    predicted_pass
                    == expected["expected_pass"]
                )

                blur_ok = (
                    predicted_blur
                    == expected["blur"]
                )

                glare_ok = (
                    predicted_glare
                    == expected["glare"]
                )

                brightness_ok = (
                    predicted_brightness
                    == expected["brightness_low"]
                )

                contrast_ok = (
                    predicted_contrast
                    == expected["contrast_low"]
                )

                resolution_ok = (
                    predicted_resolution
                    == expected["resolution_bad"]
                )

                if pass_ok:
                    pass_correct += 1
                    augmentation_stats[
                        document_type
                    ]["pass"] += 1

                if blur_ok:
                    blur_correct += 1
                    augmentation_stats[
                        document_type
                    ]["blur"] += 1

                if glare_ok:
                    glare_correct += 1
                    augmentation_stats[
                        document_type
                    ]["glare"] += 1

                if brightness_ok:
                    augmentation_stats[
                        document_type
                    ]["brightness"] += 1

                if contrast_ok:
                    augmentation_stats[
                        document_type
                    ]["contrast"] += 1

                if resolution_ok:
                    augmentation_stats[
                        document_type
                    ]["resolution"] += 1

                writer.writerow([

                    filename,

                    document_type,

                    augmentation,

                    expected["expected_pass"],

                    predicted_pass,

                    pass_ok,

                    expected["blur"],

                    predicted_blur,

                    blur_ok,

                    expected["glare"],

                    predicted_glare,

                    glare_ok,

                    expected["brightness_low"],

                    predicted_brightness,

                    brightness_ok,

                    expected["contrast_low"],

                    predicted_contrast,

                    contrast_ok,

                    expected["resolution_bad"],

                    predicted_resolution,

                    resolution_ok,

                    result["score"],

                    result["quality"],

                    round(
                        latency,
                        2,
                    ),

                ])

                print(
                    f"{filename:<40}"
                    f"{result['quality']:<12}"
                    f"{result['score']:>5}"
                )

            except Exception as e:

                writer.writerow([

                    filename,

                    document_type,

                    augmentation,

                    "",

                    "ERROR",

                    False,

                    "",

                    "",

                    False,

                    "",

                    "",

                    False,

                    "",

                    "",

                    False,

                    "",

                    "",

                    False,

                    "",

                    "",

                    False,

                    0,

                    "ERROR",

                    0,

                ])

                print(
                    f"{filename} -> ERROR"
                )

                print(e)

# ==========================================================
# Finish
# ==========================================================

csv_file.close()

# ==========================================================
# Summary
# ==========================================================

pass_accuracy = (
    pass_correct
    / max(total_images, 1)
) * 100

blur_accuracy = (
    blur_correct
    / max(total_images, 1)
) * 100

glare_accuracy = (
    glare_correct
    / max(total_images, 1)
) * 100

avg_latency = (
    total_latency
    / max(total_images, 1)
)

print("\n")
print("=" * 70)
print("QUALITY ANALYZER EVALUATION COMPLETE")
print("=" * 70)

print(f"Images Evaluated      : {total_images}")

print(f"Pass Accuracy         : {pass_accuracy:.2f}%")

print(f"Blur Accuracy         : {blur_accuracy:.2f}%")

print(f"Glare Accuracy        : {glare_accuracy:.2f}%")

print(f"Average Latency       : {avg_latency:.2f} ms")

print(f"Results CSV           : {RESULTS_CSV}")

print("=" * 70)

# ==========================================================
# Per Document Statistics
# ==========================================================

print("\n")
print("=" * 70)
print("PER DOCUMENT PERFORMANCE")
print("=" * 70)

for document, stats in augmentation_stats.items():

    total = max(stats["total"], 1)

    print()

    print(f"{document}")

    print(f"Images              : {stats['total']}")

    print(
        f"Pass Accuracy       : "
        f"{(stats['pass']/total)*100:.2f}%"
    )

    print(
        f"Blur Accuracy       : "
        f"{(stats['blur']/total)*100:.2f}%"
    )

    print(
        f"Glare Accuracy      : "
        f"{(stats['glare']/total)*100:.2f}%"
    )

    print(
        f"Brightness Accuracy : "
        f"{(stats['brightness']/total)*100:.2f}%"
    )

    print(
        f"Contrast Accuracy   : "
        f"{(stats['contrast']/total)*100:.2f}%"
    )

    print(
        f"Resolution Accuracy : "
        f"{(stats['resolution']/total)*100:.2f}%"
    )

print("\n")
print("=" * 70)
print("QUALITY EVALUATION FINISHED")
print("=" * 70)