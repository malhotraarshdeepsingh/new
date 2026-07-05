from pathlib import Path
from paddleocr import PaddleOCR
import json
import os
import re

# Initialize OCR once
ocr = PaddleOCR(
    use_angle_cls=False,
    lang="en"
)

def extract_text(image_path):
    result = ocr.ocr(str(image_path))

    output = {
        "file": image_path.name,
        "pan_number": None,
        "dob": None,
        "words": [],
        "raw_text": ""
    }

    texts = []

    if result and len(result) > 0:
        for line in result[0]:
            text = line[1][0]
            confidence = line[1][1]

            texts.append(text)

            output["words"].append({
                "text": text,
                "confidence": float(confidence)
            })

    output["raw_text"] = "\n".join(texts)

    # PAN Extraction
    pan_pattern = r"[A-Z]{5}[0-9]{4}[A-Z]"
    pan_match = re.search(pan_pattern, output["raw_text"])

    if pan_match:
        output["pan_number"] = pan_match.group()

    # DOB Extraction
    dob_pattern = r"\d{2}/\d{2}/\d{4}"
    dob_match = re.search(dob_pattern, output["raw_text"])

    if dob_match:
        output["dob"] = dob_match.group()

    # Save JSON
    os.makedirs("outputs", exist_ok=True)

    json_file = (
        image_path.stem + ".json"
    )

    with open(
        f"outputs/{json_file}",
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(
            output,
            f,
            indent=4,
            ensure_ascii=False
        )

    return output


# ---------------------------
# DATASET PATH
# ---------------------------

folder = Path(
    r"C:\Users\Arsh\Documents\academic-internship\archive\train\images"
)

print("Folder exists:", folder.exists())

if not folder.exists():
    raise FileNotFoundError(
        f"Folder not found: {folder}"
    )

count = 0

for image_file in folder.iterdir():

    if not image_file.is_file():
        continue

    if image_file.suffix.lower() not in [
        ".jpg",
        ".jpeg",
        ".png"
    ]:
        continue

    count += 1

    print(f"\n--- Processing {image_file.name} ---")

    try:
        result = extract_text(image_file)

        print(
            f"PAN: {result['pan_number']}"
        )

        print(
            f"DOB: {result['dob']}"
        )

        print(
            f"Words Found: {len(result['words'])}"
        )

    except Exception as e:
        print(
            f"ERROR processing {image_file.name}: {e}"
        )

    # Remove this if you want the full dataset
    if count >= 20:
        break

print("\nFinished Processing.")