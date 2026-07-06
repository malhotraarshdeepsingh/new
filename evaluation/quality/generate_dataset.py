import random
import shutil
from pathlib import Path

import cv2
import numpy as np

# ==========================================================
# Configuration
# ==========================================================

ROOT = Path(__file__).resolve().parents[2]

DATASET_PATH = ROOT / "datasets"

OUTPUT_DIR = ROOT / "evaluation" / "quality" / "dataset"

DOCUMENTS = [
    "aadhaar",
    "pan",
    "passport",
    "dl",
    "voterid",
]

IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".webp",
}

# ==========================================================
# Utilities
# ==========================================================

def ensure_dir(path: Path):
    path.mkdir(parents=True, exist_ok=True)


def save_image(image, path: Path):
    ensure_dir(path.parent)
    cv2.imwrite(str(path), image)


# ==========================================================
# Augmentations
# ==========================================================

def gaussian_blur(image, kernel=9):
    return cv2.GaussianBlur(
        image,
        (kernel, kernel),
        0,
    )


def motion_blur(image, kernel_size=15):

    kernel = np.zeros(
        (kernel_size, kernel_size)
    )

    kernel[
        kernel_size // 2,
        :
    ] = np.ones(kernel_size)

    kernel = kernel / kernel_size

    return cv2.filter2D(
        image,
        -1,
        kernel,
    )


def add_noise(
    image,
    sigma=20,
):

    noise = np.random.normal(
        0,
        sigma,
        image.shape,
    ).astype(np.float32)

    noisy = image.astype(np.float32)

    noisy += noise

    noisy = np.clip(
        noisy,
        0,
        255,
    )

    return noisy.astype(
        np.uint8
    )


def dark_image(
    image,
    factor=0.45,
):

    return cv2.convertScaleAbs(

        image,

        alpha=factor,

        beta=0,

    )


def bright_image(
    image,
    factor=1.6,
):

    return cv2.convertScaleAbs(

        image,

        alpha=factor,

        beta=0,

    )


def add_glare(image):

    output = image.copy()

    h, w = output.shape[:2]

    overlay = np.zeros_like(output)

    center = (
        random.randint(
            w // 4,
            3 * w // 4,
        ),
        random.randint(
            h // 4,
            3 * h // 4,
        ),
    )

    radius = min(h, w) // 5

    cv2.circle(

        overlay,

        center,

        radius,

        (255, 255, 255),

        -1,

    )

    overlay = cv2.GaussianBlur(
        overlay,
        (0, 0),
        75,
    )

    return cv2.addWeighted(

        output,

        1,

        overlay,

        0.8,

        0,

    )


def rotate(
    image,
    angle,
):

    h, w = image.shape[:2]

    matrix = cv2.getRotationMatrix2D(

        (w / 2, h / 2),

        angle,

        1,

    )

    return cv2.warpAffine(

        image,

        matrix,

        (w, h),

        borderValue=(255, 255, 255),

    )


def crop_document(
    image,
    percent=0.12,
):

    h, w = image.shape[:2]

    dx = int(w * percent)

    dy = int(h * percent)

    return image[
        dy:h,
        dx:w,
    ]


def jpeg_compression(
    image,
    quality=20,
):

    encode = [
        int(cv2.IMWRITE_JPEG_QUALITY),
        quality,
    ]

    _, enc = cv2.imencode(
        ".jpg",
        image,
        encode,
    )

    return cv2.imdecode(
        enc,
        1,
    )


def perspective_transform(
    image,
):

    h, w = image.shape[:2]

    src = np.float32([
        [0, 0],
        [w, 0],
        [0, h],
        [w, h],
    ])

    shift = 40

    dst = np.float32([
        [shift, 0],
        [w - shift, shift],
        [0, h],
        [w, h - shift],
    ])

    matrix = cv2.getPerspectiveTransform(
        src,
        dst,
    )

    return cv2.warpPerspective(

        image,

        matrix,

        (w, h),

        borderValue=(255, 255, 255),

    )

# ==========================================================
# Mapping
# ==========================================================

AUGMENTATIONS = {

    "original": lambda x: x,

    "blur": gaussian_blur,

    "motion_blur": motion_blur,

    "noise": add_noise,

    "dark": dark_image,

    "bright": bright_image,

    "glare": add_glare,

    "rotate": lambda x: rotate(x, 15),

    "crop": crop_document,

    "jpeg": jpeg_compression,

    "perspective": perspective_transform,

}

import csv

# ==========================================================
# Labels
# ==========================================================

LABELS_CSV = OUTPUT_DIR / "labels.csv"

ensure_dir(OUTPUT_DIR)

csv_file = open(
    LABELS_CSV,
    "w",
    newline="",
    encoding="utf-8",
)

writer = csv.writer(csv_file)

writer.writerow([
    "filename",
    "document_type",
    "augmentation",

    "expected_quality",
    "expected_score",

    "blur",
    "brightness_low",
    "brightness_high",
    "contrast_low",
    "glare",
    "resolution_bad",

    "skew",
    "perspective",
])

# ==========================================================
# Dataset Generation
# ==========================================================

generated = 0

print("=" * 70)
print("Generating Quality Evaluation Dataset")
print("=" * 70)

for document in DOCUMENTS:

    source_folder = DATASET_PATH / document

    if not source_folder.exists():

        print(f"Skipping {document}")

        continue

    print(f"\nProcessing {document}")

    for image_path in sorted(source_folder.iterdir()):

        if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
            continue

        image = cv2.imread(str(image_path))

        if image is None:
            continue

        for aug_name, aug_func in AUGMENTATIONS.items():

            output_folder = (
                OUTPUT_DIR
                / document
                / aug_name
            )

            ensure_dir(output_folder)

            try:

                transformed = aug_func(image.copy())

            except Exception as e:

                print(
                    f"Failed {image_path.name} -> {aug_name}"
                )

                print(e)

                continue

            filename = (
                image_path.stem
                + "_"
                + aug_name
                + image_path.suffix
            )

            output_path = (
                output_folder
                / filename
            )

            save_image(
                transformed,
                output_path,
            )

            # ------------------------------------------
            # Expected Labels
            # ------------------------------------------

            blur = aug_name in {
                "blur",
                "motion_blur",
            }

            brightness_low = (
                aug_name == "dark"
            )

            brightness_high = (
                aug_name == "bright"
            )

            contrast_low = aug_name in {
                "blur",
                "motion_blur",
                "jpeg",
                "noise"
            }

            glare = (
                aug_name == "glare"
            )

            resolution_bad = (
                aug_name == "crop"
            )

            skew = (
                aug_name == "rotate"
            )

            perspective = (
                aug_name == "perspective"
            )

            EXPECTED_SCORES = {
                "original": 95,
                "blur": 60,
                "motion_blur": 50,
                "noise": 70,
                "dark": 65,
                "bright": 65,
                "glare": 45,
                "rotate": 75,
                "crop": 60,
                "jpeg": 70,
                "perspective": 70,
            }

            expected_score = EXPECTED_SCORES[aug_name]

            if expected_score >= 90:
                expected_quality = "Excellent"
            elif expected_score >= 75:
                expected_quality = "Good"
            elif expected_score >= 60:
                expected_quality = "Fair"
            else:
                expected_quality = "Poor"

            writer.writerow([
                filename,
                document,
                aug_name,

                expected_quality,
                expected_score,

                blur,
                brightness_low,
                brightness_high,
                contrast_low,
                glare,
                resolution_bad,

                skew,
                perspective,
            ])

            generated += 1

csv_file.close()

# ==========================================================
# Summary
# ==========================================================

print("\n" + "=" * 70)

print("QUALITY DATASET GENERATED")

print("=" * 70)

print(f"Generated Images : {generated}")

print(f"Dataset Folder   : {OUTPUT_DIR}")

print(f"Labels CSV       : {LABELS_CSV}")

print("=" * 70)