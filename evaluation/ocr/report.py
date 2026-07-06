import json
from pathlib import Path

import pandas as pd

# ==========================================================
# Configuration
# ==========================================================

EVAL_DIR = Path("evaluation/ocr")

SUMMARY_JSON = EVAL_DIR / "summary.json"

PER_DOCUMENT_CSV = EVAL_DIR / "per_document_metrics.csv"

REPORT_MD = EVAL_DIR / "report.md"

# ==========================================================
# Load Data
# ==========================================================

with open(
    SUMMARY_JSON,
    "r",
    encoding="utf-8",
) as f:

    summary = json.load(f)

per_document = pd.read_csv(
    PER_DOCUMENT_CSV
)

# ==========================================================
# Best & Worst Documents
# ==========================================================

best = per_document.sort_values(
    "avg_confidence",
    ascending=False,
).iloc[0]

worst = per_document.sort_values(
    "avg_confidence",
).iloc[0]

# ==========================================================
# Report
# ==========================================================

lines = []

lines.append("# OCR Evaluation Report\n")

# ----------------------------------------------------------

lines.append("## Dataset\n")

lines.append(
    f"- Images Evaluated: **{summary['total_images']}**"
)

lines.append(
    f"- Document Types: **{len(per_document)}**\n"
)

# ----------------------------------------------------------

lines.append("## Overall Performance\n")

lines.append("| Metric | Value |")

lines.append("|--------|------:|")

lines.append(
    f"| Successful Images | {summary['successful']} |"
)

lines.append(
    f"| Failed Images | {summary['failed']} |"
)

lines.append(
    f"| Success Rate | {summary['success_rate']}% |"
)

lines.append(
    f"| Average OCR Confidence | {summary['average_confidence']} |"
)

lines.append(
    f"| Average Words/Image | {summary['average_words']} |"
)

lines.append(
    f"| Average Latency | {summary['average_latency_ms']} ms |\n"
)

# ----------------------------------------------------------

lines.append("## Per-Document Performance\n")

lines.append(
    per_document.to_markdown(
        index=False
    )
)

lines.append("\n")

# ----------------------------------------------------------

lines.append("## Best Performing Document\n")

lines.append(
    f"- **{best['document']}**"
)

lines.append(
    f"- Average Confidence: **{best['avg_confidence']}**"
)

lines.append(
    f"- Average Words/Image: **{best['avg_words']}**"
)

lines.append(
    f"- Average Latency: **{best['avg_latency_ms']} ms**\n"
)

# ----------------------------------------------------------

lines.append("## Lowest Performing Document\n")

lines.append(
    f"- **{worst['document']}**"
)

lines.append(
    f"- Average Confidence: **{worst['avg_confidence']}**"
)

lines.append(
    f"- Average Words/Image: **{worst['avg_words']}**"
)

lines.append(
    f"- Average Latency: **{worst['avg_latency_ms']} ms**\n"
)

# ----------------------------------------------------------

lines.append("## Generated Files\n")

lines.append("- summary.csv")

lines.append("- summary.json")

lines.append("- per_document_metrics.csv")

lines.append("- confidence_histogram.png")

lines.append("- latency_histogram.png")

lines.append("- word_count_histogram.png")

lines.append("- lowest_confidence.csv")

lines.append("- report.md\n")

# ----------------------------------------------------------

lines.append("## Observations\n")

if summary["average_confidence"] >= 0.98:

    observation = (
        "OCR performance is excellent. Text recognition is highly "
        "reliable across the evaluated document types."
    )

elif summary["average_confidence"] >= 0.95:

    observation = (
        "OCR performance is very good. Most text is extracted "
        "accurately with only occasional recognition errors."
    )

elif summary["average_confidence"] >= 0.90:

    observation = (
        "OCR performance is acceptable but could benefit from "
        "additional image preprocessing for difficult documents."
    )

else:

    observation = (
        "OCR confidence is relatively low. Image quality "
        "enhancements should be investigated."
    )

lines.append(observation)

lines.append("")

lines.append(
    "Review `lowest_confidence.csv` to identify images requiring "
    "preprocessing improvements."
)

# ----------------------------------------------------------

lines.append("\n## Conclusion\n")

lines.append(
    "The OCR evaluation demonstrates the effectiveness of the "
    "PaddleOCR module across the selected KYC documents. "
    "Average confidence, latency and document-wise statistics "
    "can be used to monitor future improvements and regressions."
)

# ==========================================================
# Save
# ==========================================================

with open(
    REPORT_MD,
    "w",
    encoding="utf-8",
) as f:

    f.write(
        "\n".join(lines)
    )

# ==========================================================
# Console
# ==========================================================

print("=" * 70)
print("OCR REPORT GENERATED")
print("=" * 70)

print(f"Report               : {REPORT_MD}")

print("=" * 70)