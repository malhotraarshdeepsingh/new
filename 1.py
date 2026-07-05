from pathlib import Path
from paddleocr import PaddleOCR
import json
import os

# Load model once
ocr = PaddleOCR(
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False
)

def extract_text(image_path):
    result = ocr.predict(str(image_path))

    output = {
        "file": os.path.basename(str(image_path)),
        "words": [],
        "raw_text": ""
    }

    # Debug first image if needed
    # print(result)

    if len(result) > 0:
        page = result[0]

        # PaddleOCR v3 commonly exposes these keys
        texts = page.get("rec_texts", [])
        scores = page.get("rec_scores", [])

        output["raw_text"] = "\n".join(texts)

        for text, score in zip(texts, scores):
            output["words"].append({
                "text": text,
                "conf": float(score)
            })

    os.makedirs("outputs", exist_ok=True)

    json_name = (
        os.path.splitext(os.path.basename(str(image_path)))[0]
        + ".json"
    )

    with open(f"outputs/{json_name}", "w") as f:
        json.dump(output, f, indent=4)

    return output


# --------------------
# Test Code
# --------------------

folder = Path(
    "/home/codespace/.cache/kagglehub/datasets/nagendra048/pan-card-dataset/versions/1/train/images"
)

count = 0

for image_file in folder.iterdir():
    if not image_file.is_file():
        continue

    count += 1

    print(f"\n--- {image_file.name} ---")

    try:
        result = extract_text(image_file)

        print("Words found:", len(result["words"]))

        if result["raw_text"]:
            print(result["raw_text"][:200])

    except Exception as e:
        print(f"ERROR: {e}")

    if count >= 20:
        break