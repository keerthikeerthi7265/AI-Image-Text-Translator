import argparse
from pathlib import Path

import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_text(image_path):
    image = Image.open(image_path)
    text = pytesseract.image_to_string(image)
    return text


def main():
    parser = argparse.ArgumentParser(description="Extract text from an image")
    parser.add_argument("image_path", help="Path to the image file")
    args = parser.parse_args()

    image_file = Path(args.image_path)
    if not image_file.exists():
        raise SystemExit(f"Image not found: {image_file}")

    print(extract_text(str(image_file)))


if __name__ == "__main__":
    main()