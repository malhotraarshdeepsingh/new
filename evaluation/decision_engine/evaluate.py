import csv
import json
import time
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from decision.engine import DecisionEngine

# ==========================================================
# Configuration
# ==========================================================

TEST_CASES_DIR = (
    Path(__file__).parent
    / "test_cases"
)

OUTPUT_DIR = (
    Path(__file__).parent
)

RESULTS_CSV = (
    OUTPUT_DIR
    / "results.csv"
)

# ==========================================================
# Decision Engine
# ==========================================================

engine = DecisionEngine()

# ==========================================================
# Create CSV
# ==========================================================

csv_file = open(
    RESULTS_CSV,
    "w",
    newline="",
    encoding="utf-8",
)

writer = csv.writer(csv_file)

writer.writerow([

    "case_id",

    "category",

    "workflow",

    "expected",

    "predicted",

    "correct",

    "confidence",

    "verified_documents",

    "missing_documents",

    "recommendations",

    "cross_matches",

    "latency_ms",

])

# ==========================================================
# Statistics
# ==========================================================

total_cases = 0

correct_cases = 0

failed_cases = 0

total_latency = 0

category_stats = {}

# ==========================================================
# Evaluation
# ==========================================================

for category_dir in sorted(TEST_CASES_DIR.iterdir()):

    if not category_dir.is_dir():
        continue

    category = category_dir.name

    print("\n" + "=" * 70)
    print(f"Category : {category}")
    print("=" * 70)

    category_stats.setdefault(
        category,
        {
            "total": 0,
            "correct": 0,
            "failed": 0,
        },
    )

    for case_file in sorted(category_dir.glob("*.json")):

        total_cases += 1
        category_stats[category]["total"] += 1

        with open(
            case_file,
            "r",
            encoding="utf-8",
        ) as f:

            case = json.load(f)

        workflow = case.get(
            "workflow",
            "individual_kyc",
        )

        documents = case.get(
            "documents",
            [],
        )

        expected = case.get(
            "expected_decision",
        )

        start = time.perf_counter()

        try:

            response = engine.evaluate(

                workflow=workflow,

                documents=documents,

            )

            latency = (
                time.perf_counter()
                - start
            ) * 1000

            total_latency += latency

            predicted = response.status.name

            is_correct = (
                predicted == expected
            )

            if is_correct:

                correct_cases += 1

                category_stats[
                    category
                ]["correct"] += 1

            verified = ",".join(
                response.verified_documents
            )

            missing = ",".join(
                response.missing_documents
            )

            recommendations = "; ".join(

                r.message

                for r in response.recommendations

            )

            writer.writerow([

                case["case_id"],

                category,

                workflow,

                expected,

                predicted,

                is_correct,

                response.confidence,

                verified,

                missing,

                recommendations,

                len(
                    response.cross_matches
                ),

                round(
                    latency,
                    2,
                ),

            ])

            print(

                f"{case['case_id']:<18}"

                f"{predicted:<22}"

                f"{response.confidence:>6}%"

            )

        except Exception as e:

            failed_cases += 1

            category_stats[
                category
            ]["failed"] += 1

            writer.writerow([

                case.get(
                    "case_id",
                    "UNKNOWN",
                ),

                category,

                workflow,

                expected,

                "ERROR",

                False,

                0,

                "",

                "",

                str(e),

                0,

                0,

            ])

            print(

                f"{case_file.name:<20}"

                f"ERROR"

            )

            print(e)

# ==========================================================
# Finish
# ==========================================================

csv_file.close()

# ==========================================================
# Summary
# ==========================================================

overall_accuracy = (
    correct_cases
    / max(total_cases, 1)
) * 100

average_latency = (
    total_latency
    / max(total_cases - failed_cases, 1)
)

print("\n")

print("=" * 70)
print("DECISION ENGINE EVALUATION COMPLETE")
print("=" * 70)

print(f"Total Cases          : {total_cases}")

print(f"Correct              : {correct_cases}")

print(f"Incorrect            : {total_cases - correct_cases - failed_cases}")

print(f"Errors               : {failed_cases}")

print(f"Accuracy             : {overall_accuracy:.2f}%")

print(f"Average Latency      : {average_latency:.2f} ms")

print(f"Results CSV          : {RESULTS_CSV}")

print("=" * 70)

# ==========================================================
# Per Category Statistics
# ==========================================================

print("\n")

print("=" * 70)
print("CATEGORY STATISTICS")
print("=" * 70)

for category, stats in category_stats.items():

    accuracy = (
        stats["correct"]
        / max(stats["total"], 1)
    ) * 100

    incorrect = (
        stats["total"]
        - stats["correct"]
        - stats["failed"]
    )

    print()

    print(f"{category}")

    print(f"  Cases      : {stats['total']}")

    print(f"  Correct    : {stats['correct']}")

    print(f"  Incorrect  : {incorrect}")

    print(f"  Errors     : {stats['failed']}")

    print(f"  Accuracy   : {accuracy:.2f}%")

print("\n")
print("=" * 70)
print("Evaluation Finished")
print("=" * 70)