import argparse
import sys
from pathlib import Path

import cv2
import numpy as np
import easyocr


def preprocess(image_path: str) -> np.ndarray:
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: cannot read image '{image_path}'", file=sys.stderr)
        sys.exit(1)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.resize(gray, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    gray = cv2.GaussianBlur(gray, (3, 3), 0)
    gray = cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 31, 2
    )
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 1))
    gray = cv2.morphologyEx(gray, cv2.MORPH_CLOSE, kernel)

    return gray


def extract_text(image_path: str, use_preprocessing: bool = False) -> str:
    image = preprocess(image_path) if use_preprocessing else image_path
    reader = easyocr.Reader(["en"], gpu=False)
    results = reader.readtext(image, detail=0, paragraph=True)
    return "\n".join(results)


def main():
    parser = argparse.ArgumentParser(description="Extract text from an image using OCR.")
    parser.add_argument("image", help="Path to the image file")
    parser.add_argument("--preprocess", action="store_true", help="Apply image preprocessing")
    args = parser.parse_args()

    path = Path(args.image)
    if not path.is_file():
        print(f"Error: '{path}' not found", file=sys.stderr)
        sys.exit(1)

    text = extract_text(str(path), use_preprocessing=args.preprocess)
    print(text)


if __name__ == "__main__":
    main()
