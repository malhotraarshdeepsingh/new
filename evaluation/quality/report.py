import json
from pathlib import Path

import pandas as pd

from metrics import Metrics

# ==========================================================
# Configuration
# ==========================================================

EVAL_DIR = Path("evaluation/quality")

RESULTS_CSV = EVAL_DIR / "results.csv"

SUMMARY_JSON = EVAL_DIR / "summary.json"

PER_DOCUMENT_CSV = (
    EVAL_DIR
    / "per_document_metrics.csv"
)

REPORT_MD = EVAL_DIR / "report.md"

# ==========================================================
# Load Results
# ==========================================================

results = pd.read_csv(
    RESULTS_CSV
)

print("=" * 70)
print("QUALITY REPORT")
print("=" * 70)

print(
    f"Loaded {len(results)} evaluation samples."
)

# ==========================================================
# Overall Metrics
# ==========================================================

summary = {

    "total_images": len(results)

}

# ----------------------------------------------------------
# Binary Metrics
# ----------------------------------------------------------

BINARY_MODULES = [

    "pass",

    "blur",

    "brightness_low",

    "brightness_high",

    "contrast",

    "glare",

    "resolution",

    "skew",

    "perspective",

]

for module in BINARY_MODULES:

    summary[module] = Metrics.binary(

        results[f"expected_{module}"],

        results[f"predicted_{module}"],

    )

# ----------------------------------------------------------
# Quality Classification
# ----------------------------------------------------------

summary["quality"] = Metrics.multiclass(

    results["expected_quality"],

    results["predicted_quality"],

)

# ----------------------------------------------------------
# Score Regression
# ----------------------------------------------------------

summary["score"] = Metrics.score(

    results["expected_score"],

    results["predicted_score"],

)

# ----------------------------------------------------------
# Latency
# ----------------------------------------------------------

summary["latency"] = Metrics.latency(

    results["latency_ms"]

)

# ==========================================================
# Save Summary
# ==========================================================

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

print()

print("Overall metrics computed.")

print(f"Summary JSON : {SUMMARY_JSON}")

print()

# ==========================================================
# Per Document Metrics
# ==========================================================

documents = sorted(
    results["document_type"].unique()
)

rows = []

for document in documents:

    df = results[
        results["document_type"] == document
    ]

    row = {

        "document": document,

        "images": len(df),

    }

    # ------------------------------------------------------
    # Binary Metrics
    # ------------------------------------------------------

    for module in BINARY_MODULES:

        metrics = Metrics.binary(

            df[f"expected_{module}"],

            df[f"predicted_{module}"],

        )

        row[f"{module}_accuracy"] = (
            metrics["accuracy"]
        )

        row[f"{module}_precision"] = (
            metrics["precision"]
        )

        row[f"{module}_recall"] = (
            metrics["recall"]
        )

        row[f"{module}_f1"] = (
            metrics["f1"]
        )

    # ------------------------------------------------------
    # Quality Classification
    # ------------------------------------------------------

    quality = Metrics.multiclass(

        df["expected_quality"],

        df["predicted_quality"],

    )

    row["quality_accuracy"] = (
        quality["accuracy"]
    )

    row["quality_precision"] = (
        quality["precision"]
    )

    row["quality_recall"] = (
        quality["recall"]
    )

    row["quality_f1"] = (
        quality["f1"]
    )

    # ------------------------------------------------------
    # Score Regression
    # ------------------------------------------------------

    score = Metrics.score(

        df["expected_score"],

        df["predicted_score"],

    )

    row["score_mae"] = (
        score["mae"]
    )

    row["score_rmse"] = (
        score["rmse"]
    )

    row["avg_score"] = round(

        df[
            "predicted_score"
        ].mean(),

        2,

    )

    # ------------------------------------------------------
    # Latency
    # ------------------------------------------------------

    latency = Metrics.latency(

        df["latency_ms"]

    )

    row["avg_latency_ms"] = (
        latency["average"]
    )

    row["min_latency_ms"] = (
        latency["minimum"]
    )

    row["max_latency_ms"] = (
        latency["maximum"]
    )

    rows.append(row)

# ==========================================================
# Save CSV
# ==========================================================

per_document = pd.DataFrame(
    rows
)

per_document.to_csv(

    PER_DOCUMENT_CSV,

    index=False,

)

print(
    f"Per-document metrics : "
    f"{PER_DOCUMENT_CSV}"
)

print()

# ==========================================================
# Markdown Report
# ==========================================================

best = per_document.sort_values(
    "pass_accuracy",
    ascending=False,
).iloc[0]

worst = per_document.sort_values(
    "pass_accuracy",
).iloc[0]

lines = []

# ==========================================================
# Title
# ==========================================================

lines.append("# Quality Evaluation Report\n")

# ==========================================================
# Dataset
# ==========================================================

lines.append("## Dataset\n")

lines.append(
    f"- Images Evaluated: **{summary['total_images']}**"
)

lines.append(
    f"- Document Types: **{len(per_document)}**"
)

lines.append(
    f"- Quality Modules: **{len(BINARY_MODULES)} Binary + Quality Score Regression**\n"
)

# ==========================================================
# Overall Binary Metrics
# ==========================================================

lines.append("## Overall Binary Metrics\n")

lines.append("| Detector | Accuracy | Precision | Recall | F1 |")
lines.append("|---------|---------:|----------:|-------:|---:|")

for detector in BINARY_MODULES:

    metric = summary[detector]

    lines.append(

        f"| {detector.replace('_',' ').title()} | "

        f"{metric['accuracy']} | "

        f"{metric['precision']} | "

        f"{metric['recall']} | "

        f"{metric['f1']} |"

    )

lines.append("")

# ==========================================================
# Quality Classification
# ==========================================================

quality = summary["quality"]

lines.append("## Quality Classification\n")

lines.append("| Metric | Value |")
lines.append("|-------|------:|")

lines.append(
    f"| Accuracy | {quality['accuracy']}% |"
)

lines.append(
    f"| Precision | {quality['precision']}% |"
)

lines.append(
    f"| Recall | {quality['recall']}% |"
)

lines.append(
    f"| F1 Score | {quality['f1']}% |\n"
)

# ==========================================================
# Score Regression
# ==========================================================

score = summary["score"]

lines.append("## Score Regression\n")

lines.append("| Metric | Value |")
lines.append("|-------|------:|")

lines.append(
    f"| MAE | {score['mae']} |"
)

lines.append(
    f"| RMSE | {score['rmse']} |\n"
)

# ==========================================================
# Latency
# ==========================================================

latency = summary["latency"]

lines.append("## Performance\n")

lines.append("| Metric | Value |")
lines.append("|-------|------:|")

lines.append(
    f"| Average | {latency['average']} ms |"
)

lines.append(
    f"| Minimum | {latency['minimum']} ms |"
)

lines.append(
    f"| Maximum | {latency['maximum']} ms |\n"
)

# ==========================================================
# Per Document
# ==========================================================

lines.append("## Per Document Performance\n")

lines.append(

    per_document.to_markdown(
        index=False
    )

)

lines.append("")

# ==========================================================
# Best / Worst
# ==========================================================

lines.append("## Best Performing Document\n")

lines.append(
    f"- **{best['document']}**"
)

lines.append(
    f"- Pass Accuracy: **{best['pass_accuracy']}%**"
)

lines.append(
    f"- Average Score: **{best['avg_score']}**"
)

lines.append(
    f"- Average Latency: **{best['avg_latency_ms']} ms**\n"
)

lines.append("## Lowest Performing Document\n")

lines.append(
    f"- **{worst['document']}**"
)

lines.append(
    f"- Pass Accuracy: **{worst['pass_accuracy']}%**"
)

lines.append(
    f"- Average Score: **{worst['avg_score']}**"
)

lines.append(
    f"- Average Latency: **{worst['avg_latency_ms']} ms**\n"
)

# ==========================================================
# Detector Ranking
# ==========================================================

lines.append("## Detector Ranking\n")

ranking = []

for detector in BINARY_MODULES:

    ranking.append(

        (

            detector,

            summary[detector]["accuracy"]

        )

    )

ranking.sort(

    key=lambda x: x[1],

    reverse=True,

)

for idx, (name, acc) in enumerate(

    ranking,

    start=1,

):

    lines.append(

        f"{idx}. **{name.replace('_',' ').title()}** — {acc}%"

    )

lines.append("")

# ==========================================================
# Observations
# ==========================================================

lines.append("## Observations\n")

overall = summary["pass"]["accuracy"]

if overall >= 98:

    lines.append(

        "The quality assessment pipeline demonstrates excellent performance. "
        "All quality detectors achieve very high accuracy."

    )

elif overall >= 95:

    lines.append(

        "The quality analyzer performs very well with only minor errors. "
        "Threshold tuning could further improve robustness."

    )

elif overall >= 90:

    lines.append(

        "The analyzer provides acceptable performance. "
        "Further tuning is recommended for challenging document images."

    )

else:

    lines.append(

        "Performance requires additional improvement before deployment."

    )

lines.append("")

lines.append(

    f"The detector with the highest accuracy is **{ranking[0][0].replace('_',' ').title()}** "

    f"({ranking[0][1]}%)."

)

lines.append(

    f"The weakest detector is **{ranking[-1][0].replace('_',' ').title()}** "

    f"({ranking[-1][1]}%)."

)

lines.append("")

# ==========================================================
# Recommendations
# ==========================================================

lines.append("## Recommendations\n")

lines.append("- Collect additional real-world mobile captures.")

lines.append("- Evaluate combined degradations (blur + glare + skew).")

lines.append("- Tune detector thresholds using failure cases.")

lines.append("- Compare OCR confidence before and after preprocessing.")

lines.append("- Periodically rerun this benchmark after model updates.")

# ==========================================================
# Generated Files
# ==========================================================

lines.append("\n## Generated Files\n")

lines.append("- results.csv")

lines.append("- summary.json")

lines.append("- per_document_metrics.csv")

lines.append("- report.md")

# ==========================================================
# Conclusion
# ==========================================================

lines.append("\n## Conclusion\n")

lines.append(

    "This evaluation summarizes the overall performance of the document "
    "quality assessment pipeline. Binary detector metrics, quality "
    "classification performance, score regression statistics, latency, "
    "and document-wise analysis provide a comprehensive benchmark for "
    "future model improvements."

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

print("QUALITY REPORT GENERATED")

print("=" * 70)

print(f"Summary JSON          : {SUMMARY_JSON}")

print(f"Per Document Metrics  : {PER_DOCUMENT_CSV}")

print(f"Markdown Report       : {REPORT_MD}")

print("=" * 70)