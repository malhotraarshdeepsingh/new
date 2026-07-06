import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    precision_recall_fscore_support,
    ConfusionMatrixDisplay,
)


# ==========================================================
# Configuration
# ==========================================================

EVAL_DIR = Path("evaluation/classifier")

CSV_PATH = EVAL_DIR / "results.csv"

SUMMARY_JSON = EVAL_DIR / "summary.json"

CONFUSION_MATRIX = EVAL_DIR / "confusion_matrix.png"

PER_CLASS_CSV = EVAL_DIR / "per_class_metrics.csv"


# ==========================================================
# Load Results
# ==========================================================

df = pd.read_csv(CSV_PATH)

true_labels = df["true_label"]

pred_labels = df["predicted_label"]

# ==========================================================
# Overall Metrics
# ==========================================================

accuracy = accuracy_score(
    true_labels,
    pred_labels,
)

precision, recall, f1, _ = precision_recall_fscore_support(
    true_labels,
    pred_labels,
    average="macro",
    zero_division=0,
)

avg_confidence = df["confidence"].mean()

avg_latency = df["latency_ms"].mean()

# ==========================================================
# Per Class Metrics
# ==========================================================

classes = sorted(df["true_label"].unique())

precision_cls, recall_cls, f1_cls, support = precision_recall_fscore_support(
    true_labels,
    pred_labels,
    labels=classes,
    zero_division=0,
)

rows = []

for i, cls in enumerate(classes):

    cls_df = df[
        df["true_label"] == cls
    ]

    accuracy_cls = cls_df["correct"].mean()

    confidence_cls = cls_df[
        "confidence"
    ].mean()

    rows.append({

        "class": cls,

        "images": int(support[i]),

        "accuracy": round(
            accuracy_cls * 100,
            2,
        ),

        "precision": round(
            precision_cls[i] * 100,
            2,
        ),

        "recall": round(
            recall_cls[i] * 100,
            2,
        ),

        "f1_score": round(
            f1_cls[i] * 100,
            2,
        ),

        "avg_confidence": round(
            confidence_cls,
            4,
        ),

    })

per_class = pd.DataFrame(rows)

per_class.to_csv(
    PER_CLASS_CSV,
    index=False,
)

# ==========================================================
# Confusion Matrix
# ==========================================================

cm = confusion_matrix(
    true_labels,
    pred_labels,
    labels=classes,
)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=classes,
)

fig, ax = plt.subplots(
    figsize=(10, 10)
)

disp.plot(
    ax=ax,
    cmap="Blues",
    xticks_rotation=90,
)

plt.tight_layout()

plt.savefig(
    CONFUSION_MATRIX,
    dpi=300,
)

plt.close()

# ==========================================================
# Summary JSON
# ==========================================================

summary = {

    "total_images": int(len(df)),

    "correct_predictions": int(
        df["correct"].sum()
    ),

    "incorrect_predictions": int(
        len(df)
        - df["correct"].sum()
    ),

    "accuracy": round(
        accuracy * 100,
        2,
    ),

    "macro_precision": round(
        precision * 100,
        2,
    ),

    "macro_recall": round(
        recall * 100,
        2,
    ),

    "macro_f1": round(
        f1 * 100,
        2,
    ),

    "average_confidence": round(
        avg_confidence,
        4,
    ),

    "average_latency_ms": round(
        avg_latency,
        2,
    ),

}

with open(
    SUMMARY_JSON,
    "w",
) as f:

    json.dump(
        summary,
        f,
        indent=4,
    )

# ==========================================================
# Console Output
# ==========================================================

print("=" * 70)

print("CLASSIFIER METRICS")

print("=" * 70)

print(f"Accuracy           : {summary['accuracy']} %")

print(f"Precision          : {summary['macro_precision']} %")

print(f"Recall             : {summary['macro_recall']} %")

print(f"F1 Score           : {summary['macro_f1']} %")

print(f"Avg Confidence     : {summary['average_confidence']}")

print(f"Avg Latency        : {summary['average_latency_ms']} ms")

print()

print(f"Per Class Metrics  : {PER_CLASS_CSV}")

print(f"Summary JSON       : {SUMMARY_JSON}")

print(f"Confusion Matrix   : {CONFUSION_MATRIX}")

print("=" * 70)