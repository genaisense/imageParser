# imageParser

CLI tool to extract text from images using [EasyOCR](https://github.com/JaidedAI/EasyOCR).

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python image_parser.py <image_path>
```

### Options

| Flag | Description |
|------|-------------|
| `--preprocess` | Apply OpenCV preprocessing (grayscale, upscale, adaptive threshold). Useful for scanned documents with uniform fonts. |

### Examples

```bash
# Basic usage
python image_parser.py photo.png

# With preprocessing for scanned documents
python image_parser.py --preprocess scan.png
```

## Preprocessing Pipeline

When `--preprocess` is enabled, the image goes through:

1. 2x upscale (cubic interpolation)
2. Grayscale conversion
3. Gaussian blur (noise reduction)
4. Adaptive Gaussian thresholding
5. Morphological closing

For stylized images (flyers, posters, etc.), the default raw mode typically produces better results.
