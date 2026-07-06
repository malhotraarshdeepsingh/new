# OCR Evaluation Report

## Dataset

- Images Evaluated: **98**
- Document Types: **6**

## Overall Performance

| Metric | Value |
|--------|------:|
| Successful Images | 98 |
| Failed Images | 0 |
| Success Rate | 100.0% |
| Average OCR Confidence | 0.8563 |
| Average Words/Image | 17.34 |
| Average Latency | 1694.98 ms |

## Per-Document Performance

| document         |   images |   avg_confidence |   avg_latency_ms |   avg_words |
|:-----------------|---------:|-----------------:|-----------------:|------------:|
| aadhaar          |       20 |           0.8311 |           994.29 |       10.2  |
| cancelled_cheque |       20 |           0.8907 |          2344.56 |       26.55 |
| dl               |        7 |           0.95   |          1849.32 |       24.43 |
| pan              |       20 |           0.8863 |          1302.32 |       14.2  |
| passport         |       11 |           0.7465 |          1154.63 |       11.27 |
| voterid          |       20 |           0.8449 |          2381.94 |       19.25 |


## Best Performing Document

- **dl**
- Average Confidence: **0.95**
- Average Words/Image: **24.43**
- Average Latency: **1849.32 ms**

## Lowest Performing Document

- **passport**
- Average Confidence: **0.7465**
- Average Words/Image: **11.27**
- Average Latency: **1154.63 ms**

## Generated Files

- summary.csv
- summary.json
- per_document_metrics.csv
- confidence_histogram.png
- latency_histogram.png
- word_count_histogram.png
- lowest_confidence.csv
- report.md

## Observations

OCR confidence is relatively low. Image quality enhancements should be investigated.

Review `lowest_confidence.csv` to identify images requiring preprocessing improvements.

## Conclusion

The OCR evaluation demonstrates the effectiveness of the PaddleOCR module across the selected KYC documents. Average confidence, latency and document-wise statistics can be used to monitor future improvements and regressions.