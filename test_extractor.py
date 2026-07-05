import json
from pathlib import Path

from extractor import DocumentExtractor

# Folder containing OCR JSON outputs
OCR_FOLDER = Path("outputs/pan")

# Maximum files to test
MAX_FILES = 20


def main():

    extractor = DocumentExtractor()

    json_files = sorted(OCR_FOLDER.glob("*.json"))

    if not json_files:
        print("No OCR files found.")
        return

    success = 0
    failed = 0

    for i, json_file in enumerate(json_files):

        if i >= MAX_FILES:
            break

        print("=" * 80)
        print(f"[{i+1}] {json_file.name}")

        try:

            with open(json_file, "r", encoding="utf-8") as f:
                ocr = json.load(f)

            raw_text = ocr["raw_text"]

            result = extractor.extract(
                document_type="pan",
                ocr_text=raw_text,
            )

            if result["success"]:

                success += 1

                print("\nExtraction Successful\n")

                print(json.dumps(
                    result["result"],
                    indent=4,
                    ensure_ascii=False,
                ))

                print()

                print(f"Model      : {result['model']}")
                print(f"Attempts   : {result['attempts']}")
                print(f"Time Taken : {result['time_taken']} sec")

            else:

                failed += 1

                print("Extraction Failed")
                print(result["error"])

        except Exception as e:

            failed += 1

            print(f"Unexpected Error : {e}")

    print("\n")
    print("=" * 80)
    print("SUMMARY")
    print("=" * 80)

    print(f"Files Tested : {success + failed}")
    print(f"Successful   : {success}")
    print(f"Failed       : {failed}")


if __name__ == "__main__":
    main()