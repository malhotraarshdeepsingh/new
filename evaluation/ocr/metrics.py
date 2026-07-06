import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# ==========================================================
# Configuration
# ==========================================================

EVAL_DIR = Path("evaluation/ocr")

SUMMARY_CSV = EVAL_DIR / "summary.csv"

SUMMARY_JSON = EVAL_DIR / "summary.json"

PER_DOCUMENT_CSV = EVAL_DIR / "per_document_metrics.csv"

CONFIDENCE_HIST = EVAL_DIR / "confidence_histogram.png"

LATENCY_HIST = EVAL_DIR / "latency_histogram.png"

WORDS_HIST = EVAL_DIR / "word_count_histogram.png"

LOWEST_CONFIDENCE = EVAL_DIR / "lowest_confidence.csv"

# ==========================================================
# Load CSV
# ==========================================================

df = pd.read_csv(SUMMARY_CSV)

success_df = df[df["status"] == "Success"].copy()

if len(success_df) == 0:
    raise RuntimeError("No successful OCR results found.")

# ==========================================================
# Overall Metrics
# ==========================================================

total_images = len(df)

successful = len(success_df)

failed = total_images - successful

success_rate = successful / total_images * 100

avg_confidence = success_df[
    "average_confidence"
].mean()

avg_latency = success_df[
    "latency_ms"
].mean()

avg_words = success_df[
    "words"
].mean()

# ==========================================================
# Per Document Metrics
# ==========================================================

rows = []

for document in sorted(
    success_df["document_type"].unique()
):

    doc = success_df[
        success_df["document_type"] == document
    ]

    rows.append({

        "document": document,

        "images": len(doc),

        "avg_confidence": round(
            doc["average_confidence"].mean(),
            4,
        ),

        "avg_latency_ms": round(
            doc["latency_ms"].mean(),
            2,
        ),

        "avg_words": round(
            doc["words"].mean(),
            2,
        ),

    })

per_document = pd.DataFrame(rows)

per_document.to_csv(
    PER_DOCUMENT_CSV,
    index=False,
)

# ==========================================================
# Lowest Confidence Images
# ==========================================================

lowest = success_df.sort_values(
    by="average_confidence"
).head(10)

lowest.to_csv(
    LOWEST_CONFIDENCE,
    index=False,
)

# ==========================================================
# Confidence Histogram
# ==========================================================

plt.figure(figsize=(8,5))

plt.hist(
    success_df["average_confidence"],
    bins=20,
)

plt.title(
    "OCR Confidence Distribution"
)

plt.xlabel(
    "Average Confidence"
)

plt.ylabel(
    "Images"
)

plt.tight_layout()

plt.savefig(
    CONFIDENCE_HIST,
    dpi=300,
)

plt.close()

# ==========================================================
# Word Count Histogram
# ==========================================================

plt.figure(figsize=(8,5))

plt.hist(
    success_df["words"],
    bins=20,
)

plt.title(
    "Detected Word Count Distribution"
)

plt.xlabel(
    "Words"
)

plt.ylabel(
    "Images"
)

plt.tight_layout()

plt.savefig(
    WORDS_HIST,
    dpi=300,
)

plt.close()

# ==========================================================
# Latency Histogram
# ==========================================================

plt.figure(figsize=(8,5))

plt.hist(
    success_df["latency_ms"],
    bins=20,
)

plt.title(
    "OCR Latency Distribution"
)

plt.xlabel(
    "Latency (ms)"
)

plt.ylabel(
    "Images"
)

plt.tight_layout()

plt.savefig(
    LATENCY_HIST,
    dpi=300,
)

plt.close()

# ==========================================================
# Summary JSON
# ==========================================================

summary = {

    "total_images": int(total_images),

    "successful": int(successful),

    "failed": int(failed),

    "success_rate": round(
        success_rate,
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

    "average_words": round(
        avg_words,
        2,
    ),

}

with open(
    SUMMARY_JSON,
    "w",
    encoding="utf-8",
) as f:

    json.dump(
        summary,
        f,
        indent=4,
    )

# ==========================================================
# Console
# ==========================================================

print("="*70)

print("OCR METRICS")

print("="*70)

print(f"Images               : {total_images}")

print(f"Successful           : {successful}")

print(f"Failed               : {failed}")

print(f"Success Rate         : {success_rate:.2f}%")

print(f"Average Confidence   : {avg_confidence:.4f}")

print(f"Average Words/Image  : {avg_words:.2f}")

print(f"Average Latency      : {avg_latency:.2f} ms")

print()

print(f"Summary JSON         : {SUMMARY_JSON}")

print(f"Per Document CSV     : {PER_DOCUMENT_CSV}")

print(f"Lowest Confidence    : {LOWEST_CONFIDENCE}")

print(f"Confidence Histogram : {CONFIDENCE_HIST}")

print(f"Latency Histogram    : {LATENCY_HIST}")

print(f"Word Histogram       : {WORDS_HIST}")

print("="*70)