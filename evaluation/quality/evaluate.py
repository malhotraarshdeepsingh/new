import csv
import time
from pathlib import Path
import sys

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
# Helper Functions
# ==========================================================

def to_bool(value):

    if isinstance(value, bool):
        return value

    if pd.isna(value):
        return False

    return str(value).strip().lower() in (
        "true",
        "1",
        "yes",
    )


# ==========================================================
# Load Labels
# ==========================================================

labels = pd.read_csv(
    LABELS_CSV
)

label_lookup = {}

for _, row in labels.iterrows():

    expected = {

        "document_type": row["document_type"],

        "augmentation": row["augmentation"],

        "expected_quality": row["expected_quality"],

        "expected_score": float(
            row["expected_score"]
        ),

        "blur": to_bool(
            row["blur"]
        ),

        "brightness_low": to_bool(
            row["brightness_low"]
        ),

        "brightness_high": to_bool(
            row["brightness_high"]
        ),

        "contrast_low": to_bool(
            row["contrast_low"]
        ),

        "glare": to_bool(
            row["glare"]
        ),

        "resolution_bad": to_bool(
            row["resolution_bad"]
        ),

        "skew": to_bool(
            row["skew"]
        ),

        "perspective": to_bool(
            row["perspective"]
        ),
    }

    expected["expected_pass"] = not any([

        expected["blur"],

        expected["brightness_low"],

        expected["brightness_high"],

        expected["contrast_low"],

        expected["glare"],

        expected["resolution_bad"],

        expected["skew"],

        expected["perspective"],

    ])

    label_lookup[
        row["filename"]
    ] = expected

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

    "expected_quality",
    "predicted_quality",

    "expected_score",
    "predicted_score",
    "score_error",

    "expected_blur",
    "predicted_blur",
    "blur_correct",

    "expected_brightness_low",
    "predicted_brightness_low",
    "brightness_low_correct",

    "expected_brightness_high",
    "predicted_brightness_high",
    "brightness_high_correct",

    "expected_contrast",
    "predicted_contrast",
    "contrast_correct",

    "expected_glare",
    "predicted_glare",
    "glare_correct",

    "expected_resolution",
    "predicted_resolution",
    "resolution_correct",

    "expected_skew",
    "predicted_skew",
    "skew_correct",

    "expected_perspective",
    "predicted_perspective",
    "perspective_correct",

    "latency_ms",
])

# ==========================================================
# Statistics
# ==========================================================

total_images = 0

total_latency = 0.0

total_score_error = 0.0

pass_correct = 0

blur_correct = 0

brightness_low_correct = 0

brightness_high_correct = 0

contrast_correct = 0

glare_correct = 0

resolution_correct = 0

skew_correct = 0

perspective_correct = 0

augmentation_stats = {}

for document in label_lookup.values():

    name = document["document_type"]

    if name not in augmentation_stats:

        augmentation_stats[name] = {

            "total": 0,

            "pass": 0,

            "blur": 0,

            "brightness_low": 0,

            "brightness_high": 0,

            "contrast": 0,

            "glare": 0,

            "resolution": 0,

            "skew": 0,

            "perspective": 0,

            "score_error": 0.0,
        }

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

    for augmentation_dir in sorted(document_dir.iterdir()):

        if not augmentation_dir.is_dir():
            continue

        augmentation = augmentation_dir.name

        for image_path in sorted(augmentation_dir.iterdir()):

            if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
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

                # -------------------------------------------------
                # Predictions
                # -------------------------------------------------

                predicted_quality = result[
                    "quality"
                ]

                predicted_score = result[
                    "score"
                ]

                predicted_pass = (
                    predicted_quality != "Poor"
                )

                predicted_blur = result[
                    "blur"
                ]["blurry"]

                predicted_brightness_low = (
                    result["brightness"]["low"]
                )

                predicted_brightness_high = (
                    result["brightness"]["overexposed"]
                )

                predicted_contrast = (
                    result["contrast"]["low"]
                )

                predicted_glare = (
                    result["glare"]["present"]
                )

                predicted_resolution = (
                    not result[
                        "resolution"
                    ]["good"]
                )

                predicted_skew = (
                    result["skew"][
                        "needs_correction"
                    ]
                )

                predicted_perspective = (
                    result["perspective"][
                        "correctable"
                    ]
                )

                score_error = abs(
                    predicted_score
                    -
                    expected[
                        "expected_score"
                    ]
                )

                total_score_error += (
                    score_error
                )

                # -------------------------------------------------
                # Accuracy
                # -------------------------------------------------

                pass_ok = (
                    predicted_pass
                    ==
                    expected[
                        "expected_pass"
                    ]
                )

                blur_ok = (
                    predicted_blur
                    ==
                    expected["blur"]
                )

                brightness_low_ok = (
                    predicted_brightness_low
                    ==
                    expected[
                        "brightness_low"
                    ]
                )

                brightness_high_ok = (
                    predicted_brightness_high
                    ==
                    expected[
                        "brightness_high"
                    ]
                )

                contrast_ok = (
                    predicted_contrast
                    ==
                    expected[
                        "contrast_low"
                    ]
                )

                glare_ok = (
                    predicted_glare
                    ==
                    expected[
                        "glare"
                    ]
                )

                resolution_ok = (
                    predicted_resolution
                    ==
                    expected[
                        "resolution_bad"
                    ]
                )

                skew_ok = (
                    predicted_skew
                    ==
                    expected[
                        "skew"
                    ]
                )

                perspective_ok = (
                    predicted_perspective
                    ==
                    expected[
                        "perspective"
                    ]
                )

                # -------------------------------------------------
                # Statistics
                # -------------------------------------------------

                stats = augmentation_stats[
                    document_type
                ]

                stats[
                    "score_error"
                ] += score_error

                if pass_ok:
                    pass_correct += 1
                    stats["pass"] += 1

                if blur_ok:
                    blur_correct += 1
                    stats["blur"] += 1

                if brightness_low_ok:
                    brightness_low_correct += 1
                    stats[
                        "brightness_low"
                    ] += 1

                if brightness_high_ok:
                    brightness_high_correct += 1
                    stats[
                        "brightness_high"
                    ] += 1

                if contrast_ok:
                    contrast_correct += 1
                    stats[
                        "contrast"
                    ] += 1

                if glare_ok:
                    glare_correct += 1
                    stats[
                        "glare"
                    ] += 1

                if resolution_ok:
                    resolution_correct += 1
                    stats[
                        "resolution"
                    ] += 1

                if skew_ok:
                    skew_correct += 1
                    stats[
                        "skew"
                    ] += 1

                if perspective_ok:
                    perspective_correct += 1
                    stats[
                        "perspective"
                    ] += 1

                # -------------------------------------------------
                # CSV
                # -------------------------------------------------

                writer.writerow([

                    filename,

                    document_type,

                    augmentation,

                    expected[
                        "expected_pass"
                    ],

                    predicted_pass,

                    pass_ok,

                    expected[
                        "expected_quality"
                    ],

                    predicted_quality,

                    expected[
                        "expected_score"
                    ],

                    round(
                        predicted_score,
                        2,
                    ),

                    round(
                        score_error,
                        2,
                    ),

                    expected["blur"],
                    predicted_blur,
                    blur_ok,

                    expected[
                        "brightness_low"
                    ],
                    predicted_brightness_low,
                    brightness_low_ok,

                    expected[
                        "brightness_high"
                    ],
                    predicted_brightness_high,
                    brightness_high_ok,

                    expected[
                        "contrast_low"
                    ],
                    predicted_contrast,
                    contrast_ok,

                    expected["glare"],
                    predicted_glare,
                    glare_ok,

                    expected[
                        "resolution_bad"
                    ],
                    predicted_resolution,
                    resolution_ok,

                    expected["skew"],
                    predicted_skew,
                    skew_ok,

                    expected[
                        "perspective"
                    ],
                    predicted_perspective,
                    perspective_ok,

                    round(
                        latency,
                        2,
                    ),
                ])

                print(
                    f"{filename:<40}"
                    f"{predicted_quality:<12}"
                    f"{predicted_score:>6.2f}"
                )

            except Exception as e:

                print(
                    f"{filename} -> ERROR"
                )

                print(e)

                writer.writerow(
                    [
                        filename,
                        document_type,
                        augmentation,
                    ]
                    +
                    ["ERROR"] * 34
                )

# ==========================================================
# Finish
# ==========================================================

csv_file.close()

# ==========================================================
# Overall Summary
# ==========================================================

def percentage(correct, total):

    return (
        correct
        / max(total, 1)
    ) * 100


avg_latency = (
    total_latency
    / max(total_images, 1)
)

avg_score_error = (
    total_score_error
    / max(total_images, 1)
)

print("\n")
print("=" * 70)
print("QUALITY ANALYZER EVALUATION COMPLETE")
print("=" * 70)

print(f"Images Evaluated             : {total_images}")

print()

print(
    f"Pass Accuracy               : "
    f"{percentage(pass_correct,total_images):.2f}%"
)

print(
    f"Blur Accuracy               : "
    f"{percentage(blur_correct,total_images):.2f}%"
)

print(
    f"Brightness Low Accuracy     : "
    f"{percentage(brightness_low_correct,total_images):.2f}%"
)

print(
    f"Brightness High Accuracy    : "
    f"{percentage(brightness_high_correct,total_images):.2f}%"
)

print(
    f"Contrast Accuracy           : "
    f"{percentage(contrast_correct,total_images):.2f}%"
)

print(
    f"Glare Accuracy              : "
    f"{percentage(glare_correct,total_images):.2f}%"
)

print(
    f"Resolution Accuracy         : "
    f"{percentage(resolution_correct,total_images):.2f}%"
)

print(
    f"Skew Accuracy               : "
    f"{percentage(skew_correct,total_images):.2f}%"
)

print(
    f"Perspective Accuracy        : "
    f"{percentage(perspective_correct,total_images):.2f}%"
)

print()

print(
    f"Average Score Error         : "
    f"{avg_score_error:.2f}"
)

print(
    f"Average Latency             : "
    f"{avg_latency:.2f} ms"
)

print(
    f"Results CSV                : "
    f"{RESULTS_CSV}"
)

print("=" * 70)

# ==========================================================
# Per Document Statistics
# ==========================================================

print("\n")
print("=" * 70)
print("PER DOCUMENT PERFORMANCE")
print("=" * 70)

for document, stats in augmentation_stats.items():

    total = max(
        stats["total"],
        1,
    )

    print()

    print(f"{document}")

    print(
        f"Images                     : "
        f"{stats['total']}"
    )

    print(
        f"Pass Accuracy              : "
        f"{percentage(stats['pass'], total):.2f}%"
    )

    print(
        f"Blur Accuracy              : "
        f"{percentage(stats['blur'], total):.2f}%"
    )

    print(
        f"Brightness Low Accuracy    : "
        f"{percentage(stats['brightness_low'], total):.2f}%"
    )

    print(
        f"Brightness High Accuracy   : "
        f"{percentage(stats['brightness_high'], total):.2f}%"
    )

    print(
        f"Contrast Accuracy          : "
        f"{percentage(stats['contrast'], total):.2f}%"
    )

    print(
        f"Glare Accuracy             : "
        f"{percentage(stats['glare'], total):.2f}%"
    )

    print(
        f"Resolution Accuracy        : "
        f"{percentage(stats['resolution'], total):.2f}%"
    )

    print(
        f"Skew Accuracy              : "
        f"{percentage(stats['skew'], total):.2f}%"
    )

    print(
        f"Perspective Accuracy       : "
        f"{percentage(stats['perspective'], total):.2f}%"
    )

    print(
        f"Average Score Error        : "
        f"{stats['score_error']/total:.2f}"
    )

print("\n")
print("=" * 70)
print("QUALITY EVALUATION FINISHED")
print("=" * 70)