# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

CLI tool that extracts text from images using EasyOCR with OpenCV preprocessing. English language only.

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
python image_parser.py <image_path>
```

## Architecture

Single-file app (`image_parser.py`):
- `preprocess()` — upscales 2x, converts to grayscale, applies Gaussian blur, adaptive thresholding, and morphological closing
- `extract_text()` — runs EasyOCR with `detail=0, paragraph=True` on the preprocessed image
- `main()` — argparse CLI entry point

EasyOCR runs with `gpu=False` by default.
