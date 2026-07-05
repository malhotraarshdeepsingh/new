from ultralytics import YOLO
import cv2
from pathlib import Path

# Load classifier
model = YOLO("models/Id_Classifier.pt")

# Folder containing test images
IMAGE_FOLDER = "samples"

# Supported image formats
image_extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

count = 0

for image_path in Path(IMAGE_FOLDER).iterdir():

    if image_path.suffix.lower() not in image_extensions:
        continue

    image = cv2.imread(str(image_path))

    if image is None:
        print(f"❌ Could not read {image_path.name}")
        continue

    count += 1

    results = model(image)
    result = results[0]

    predicted_class = result.names[result.probs.top1]
    confidence = float(result.probs.top1conf)

    print("=" * 60)
    print(f"Image #{count}")
    print(f"File       : {image_path.name}")
    print(f"Prediction : {predicted_class}")
    print(f"Confidence : {confidence:.4f}")

print("=" * 60)
print(f"Total images processed: {count}")