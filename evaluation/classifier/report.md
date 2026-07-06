# Classifier Evaluation Report

## Dataset

- Total Images: **995**
- Number of Classes: **5**

## Overall Performance

| Metric | Value |
|--------|------:|
| Accuracy | 98.09% |
| Precision | 87.41% |
| Recall | 93.35% |
| F1 Score | 87.48% |
| Average Confidence | 0.9894 |
| Average Inference Time | 378.53 ms |

## Per-Class Performance

| class    |   images |   accuracy |   precision |   recall |   f1_score |   avg_confidence |
|:---------|---------:|-----------:|------------:|---------:|-----------:|-----------------:|
| aadhaar  |      529 |      99.81 |       99.62 |    99.81 |      99.72 |           0.9996 |
| dl       |        7 |     100    |       41.18 |   100    |      58.33 |           0.9683 |
| pan      |      268 |      94.78 |      100    |    94.78 |      97.32 |           0.9776 |
| passport |       11 |      72.73 |      100    |    72.73 |      84.21 |           0.9302 |
| voterid  |      180 |      99.44 |       96.24 |    99.44 |      97.81 |           0.9814 |


## Best Performing Class

- **dl**
- Accuracy: **100.0%**
- Average Confidence: **0.9683**

## Worst Performing Class

- **passport**
- Accuracy: **72.73%**
- Average Confidence: **0.9302**

## Failure Analysis

- Misclassified Images: **19**
- Review the images inside the `misclassified/` folder.
- Refer to `confusion_matrix.png` for class-wise confusion.

## Files Generated

- results.csv
- per_class_metrics.csv
- summary.json
- confusion_matrix.png
- report.md

## Conclusion

The classifier performs reliably on the evaluation dataset. Remaining errors are limited to visually similar document types.