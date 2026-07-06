# Quality Evaluation Report

## Dataset

- Images Evaluated: **10945**
- Document Types: **5**
- Quality Modules: **9 Binary + Quality Score Regression**

## Overall Binary Metrics

| Detector | Accuracy | Precision | Recall | F1 |
|---------|---------:|----------:|-------:|---:|
| Pass | 59.75 | 12.21 | 55.38 | 20.01 |
| Blur | 75.66 | 42.35 | 93.77 | 58.35 |
| Brightness Low | 92.38 | 91.71 | 17.79 | 29.8 |
| Brightness High | 74.83 | 24.9 | 87.74 | 38.79 |
| Contrast | 54.91 | 26.56 | 13.59 | 17.98 |
| Glare | 44.39 | 13.89 | 98.39 | 24.34 |
| Resolution | 21.56 | 9.24 | 86.43 | 16.69 |
| Skew | 62.17 | 19.21 | 98.59 | 32.15 |
| Perspective | 80.0 | 12.78 | 20.6 | 15.78 |

## Quality Classification

| Metric | Value |
|-------|------:|
| Accuracy | 28.73% |
| Precision | 43.02% |
| Recall | 28.73% |
| F1 Score | 28.76% |

## Score Regression

| Metric | Value |
|-------|------:|
| MAE | 18.4 |
| RMSE | 22.93 |

## Performance

| Metric | Value |
|-------|------:|
| Average | 217.51 ms |
| Minimum | 13.38 ms |
| Maximum | 397146.82 ms |

## Per Document Performance

| document   |   images |   pass_accuracy |   pass_precision |   pass_recall |   pass_f1 |   blur_accuracy |   blur_precision |   blur_recall |   blur_f1 |   brightness_low_accuracy |   brightness_low_precision |   brightness_low_recall |   brightness_low_f1 |   brightness_high_accuracy |   brightness_high_precision |   brightness_high_recall |   brightness_high_f1 |   contrast_accuracy |   contrast_precision |   contrast_recall |   contrast_f1 |   glare_accuracy |   glare_precision |   glare_recall |   glare_f1 |   resolution_accuracy |   resolution_precision |   resolution_recall |   resolution_f1 |   skew_accuracy |   skew_precision |   skew_recall |   skew_f1 |   perspective_accuracy |   perspective_precision |   perspective_recall |   perspective_f1 |   quality_accuracy |   quality_precision |   quality_recall |   quality_f1 |   score_mae |   score_rmse |   avg_score |   avg_latency_ms |   min_latency_ms |   max_latency_ms |
|:-----------|---------:|----------------:|-----------------:|--------------:|----------:|----------------:|-----------------:|--------------:|----------:|--------------------------:|---------------------------:|------------------------:|--------------------:|---------------------------:|----------------------------:|-------------------------:|---------------------:|--------------------:|---------------------:|------------------:|--------------:|-----------------:|------------------:|---------------:|-----------:|----------------------:|-----------------------:|--------------------:|----------------:|----------------:|-----------------:|--------------:|----------:|-----------------------:|------------------------:|---------------------:|-----------------:|-------------------:|--------------------:|-----------------:|-------------:|------------:|-------------:|------------:|-----------------:|-----------------:|-----------------:|
| aadhaar    |     5819 |           64.44 |            13.09 |         51.61 |     20.88 |           77.23 |            44.33 |         98.58 |     61.16 |                     92.63 |                     100    |                   18.9  |               31.8  |                      76.13 |                       26.24 |                    89.79 |                40.62 |               54.37 |                 1.44 |              0.38 |          0.6  |            44.82 |             14.14 |         100    |      24.78 |                  9.09 |                   9.09 |              100    |           16.67 |           43.36 |            13.72 |         98.87 |     24.09 |                  85.2  |                   11.4  |                 9.26 |            10.22 |              28.92 |               40.28 |            28.92 |        27.5  |       19.1  |        23.64 |       51.16 |            84.84 |            44.47 |           384.19 |
| dl         |       77 |           55.84 |            13.51 |         71.43 |     22.73 |           88.31 |            69.23 |         64.29 |     66.67 |                     94.81 |                     100    |                   42.86 |               60    |                      72.73 |                       20.83 |                    71.43 |                32.26 |               55.84 |                25    |             10.71 |         15    |            53.25 |             16.28 |         100    |      28    |                  9.09 |                   9.09 |              100    |           16.67 |           85.71 |            38.89 |        100    |     56    |                  61.04 |                    7.41 |                28.57 |            11.76 |              23.38 |               42.27 |            23.38 |        23.96 |       17.81 |        21.8  |       58.4  |            85.28 |            33.36 |           195.63 |
| pan        |     2948 |           57.33 |            11.33 |         54.1  |     18.73 |           67.5  |            35.31 |         94.59 |     51.42 |                     92.2  |                      82.76 |                   17.91 |               29.45 |                      75.44 |                       24.27 |                    80.22 |                37.26 |               53.77 |                31.88 |             23.88 |         27.31 |            35.35 |             11.84 |          94.78 |      21.04 |                 55.39 |                  10.13 |               49.63 |           16.82 |           82.19 |            33.63 |         98.51 |     50.14 |                  72.05 |                   14.81 |                43.66 |            22.12 |              30.16 |               46.18 |            30.16 |        31.56 |       17.47 |        22.07 |       56.23 |           592.04 |            13.43 |        397147    |
| passport   |      121 |           60.33 |            12.24 |         54.55 |     20    |           92.56 |            88.24 |         68.18 |     76.92 |                     87.6  |                      25    |                   18.18 |               21.05 |                      59.5  |                       16.07 |                    81.82 |                26.87 |               59.5  |                41.94 |             29.55 |         34.67 |            36.36 |             10.71 |          81.82 |      18.95 |                  9.09 |                   9.09 |              100    |           16.67 |           76.03 |            23.53 |         72.73 |     35.56 |                  81.82 |                   13.33 |                18.18 |            15.38 |              23.97 |               40.42 |            23.97 |        22.91 |       19.25 |        23.95 |       54.05 |            33.14 |            13.38 |           114.82 |
| voterid    |     1980 |           49.7  |            11.51 |         67.78 |     19.68 |           81.67 |            49.74 |         81.11 |     61.67 |                     92.12 |                     100    |                   13.33 |               23.53 |                      71.11 |                       23.15 |                    93.89 |                37.14 |               57.88 |                41.04 |             36.25 |         38.5  |            56.72 |             17.36 |         100    |      29.58 |                  9.09 |                   9.09 |              100    |           16.67 |           85.91 |            39.17 |         99.44 |     56.2  |                  77.17 |                   10.23 |                19.44 |            13.41 |              26.57 |               40.41 |            26.57 |        28    |       17.71 |        22.06 |       58.91 |            66.19 |            43.34 |           162.49 |

## Best Performing Document

- **aadhaar**
- Pass Accuracy: **64.44%**
- Average Score: **51.16**
- Average Latency: **84.84 ms**

## Lowest Performing Document

- **voterid**
- Pass Accuracy: **49.7%**
- Average Score: **58.91**
- Average Latency: **66.19 ms**

## Detector Ranking

1. **Brightness Low** — 92.38%
2. **Perspective** — 80.0%
3. **Blur** — 75.66%
4. **Brightness High** — 74.83%
5. **Skew** — 62.17%
6. **Pass** — 59.75%
7. **Contrast** — 54.91%
8. **Glare** — 44.39%
9. **Resolution** — 21.56%

## Observations

Performance requires additional improvement before deployment.

The detector with the highest accuracy is **Brightness Low** (92.38%).
The weakest detector is **Resolution** (21.56%).

## Recommendations

- Collect additional real-world mobile captures.
- Evaluate combined degradations (blur + glare + skew).
- Tune detector thresholds using failure cases.
- Compare OCR confidence before and after preprocessing.
- Periodically rerun this benchmark after model updates.

## Generated Files

- results.csv
- summary.json
- per_document_metrics.csv
- report.md

## Conclusion

This evaluation summarizes the overall performance of the document quality assessment pipeline. Binary detector metrics, quality classification performance, score regression statistics, latency, and document-wise analysis provide a comprehensive benchmark for future model improvements.