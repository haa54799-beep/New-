#!/bin/sh
# Recreate omitted dependency environment. Does not extract or alter sources.
set -eu
D=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
python -m venv "$D/.venv"
"$D/.venv/bin/pip" install -r "$D/logs/requirements.lock.txt"
# RapidOCR nominally depends on GUI OpenCV. This sandbox needs headless OpenCV.
# Both distributions share cv2 files, so reinstall headless after removing GUI.
"$D/.venv/bin/pip" uninstall -y opencv-python
"$D/.venv/bin/pip" install --force-reinstall --no-deps opencv-python-headless==5.1.0.95
"$D/.venv/bin/python" -c 'import pymupdf, cv2, docx; from rapidocr_onnxruntime import RapidOCR; print("Extraction dependencies import successfully; no questions processed")'
