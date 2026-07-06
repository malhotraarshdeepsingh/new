import json
from pathlib import Path

import pandas as pd


# ==========================================================
# Configuration
# ==========================================================

EVAL_DIR = Path("evaluation/classifier")

SUMMARY_JSON = EVAL_DIR / "summary.json"

PER_CLASS_CSV = EVAL_DIR / "per_class_metrics.csv"

REPORT_MD = EVAL_DIR / "report.md"


# ==========================================================
# Load Files
# ==========================================================

with open(
    SUMMARY_JSON,
    "r",
    encoding="utf-8",
) as f:

    summary = json.load(f)

per_class = pd.read_csv(
    PER_CLASS_CSV
)


# ==========================================================
# Best & Worst Classes
# ==========================================================

best = per_class.sort_values(
    "accuracy",
    ascending=False,
).iloc[0]

worst = per_class.sort_values(
    "accuracy",
).iloc[0]


# ==========================================================
# Report
# ==========================================================

lines = []

lines.append("# Classifier Evaluation Report\n")

lines.append("## Dataset\n")

lines.append(
    f"- Total Images: **{summary['total_images']}**"
)

lines.append(
    f"- Number of Classes: **{len(per_class)}**\n"
)

# ----------------------------------------------------------

lines.append("## Overall Performance\n")

lines.append("| Metric | Value |")

lines.append("|--------|------:|")

lines.append(
    f"| Accuracy | {summary['accuracy']}% |"
)

lines.append(
    f"| Precision | {summary['macro_precision']}% |"
)

lines.append(
    f"| Recall | {summary['macro_recall']}% |"
)

lines.append(
    f"| F1 Score | {summary['macro_f1']}% |"
)

lines.append(
    f"| Average Confidence | {summary['average_confidence']} |"
)

lines.append(
    f"| Average Inference Time | {summary['average_latency_ms']} ms |\n"
)

# ----------------------------------------------------------

lines.append("## Per-Class Performance\n")

lines.append(
    per_class.to_markdown(
        index=False
    )
)

lines.append("\n")

# ----------------------------------------------------------

lines.append("## Best Performing Class\n")

lines.append(
    f"- **{best['class']}**"
)

lines.append(
    f"- Accuracy: **{best['accuracy']}%**"
)

lines.append(
    f"- Average Confidence: **{best['avg_confidence']}**\n"
)

# ----------------------------------------------------------

lines.append("## Worst Performing Class\n")

lines.append(
    f"- **{worst['class']}**"
)

lines.append(
    f"- Accuracy: **{worst['accuracy']}%**"
)

lines.append(
    f"- Average Confidence: **{worst['avg_confidence']}**\n"
)

# ----------------------------------------------------------

lines.append("## Failure Analysis\n")

incorrect = summary[
    "incorrect_predictions"
]

lines.append(
    f"- Misclassified Images: **{incorrect}**"
)

lines.append(
    "- Review the images inside the `misclassified/` folder."
)

lines.append(
    "- Refer to `confusion_matrix.png` for class-wise confusion.\n"
)

# ----------------------------------------------------------

lines.append("## Files Generated\n")

lines.append("- results.csv")

lines.append("- per_class_metrics.csv")

lines.append("- summary.json")

lines.append("- confusion_matrix.png")

lines.append("- report.md\n")

# ----------------------------------------------------------

lines.append("## Conclusion\n")

if summary["accuracy"] >= 99:

    conclusion = (
        "The classifier demonstrates excellent "
        "performance with near-perfect classification "
        "accuracy across all document types."
    )

elif summary["accuracy"] >= 95:

    conclusion = (
        "The classifier performs reliably on the "
        "evaluation dataset. Remaining errors are "
        "limited to visually similar document types."
    )

elif summary["accuracy"] >= 90:

    conclusion = (
        "The classifier achieves good overall "
        "performance but would benefit from additional "
        "training data for confusing classes."
    )

else:

    conclusion = (
        "Classifier performance requires improvement "
        "before deployment."
    )

lines.append(conclusion)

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

print("=" * 70)
print("REPORT GENERATED")
print("=" * 70)
print(f"Report : {REPORT_MD}")
print("=" * 70)