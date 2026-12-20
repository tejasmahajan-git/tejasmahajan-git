#!/usr/bin/env python3
"""Rebuild the SVG visual assets for this GitHub profile kit.

Run from this folder with: python build_assets.py
The generated SVG files are intentionally self-contained and use no external fonts,
images, scripts, or embedded raster assets.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"

def validate_svg_files():
    files = sorted(ASSETS.rglob("*.svg"))
    errors = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        if not text.startswith('<svg xmlns="http://www.w3.org/2000/svg"'):
            errors.append(f"{path}: missing SVG root")
        if text.count("<svg") != text.count("</svg>"):
            errors.append(f"{path}: unbalanced SVG root")
        if "<script" in text.lower() or "http://" in re.sub(r'<svg xmlns="http://www.w3.org/2000/svg"', "", text):
            errors.append(f"{path}: unexpected external/script content")
    if errors:
        raise SystemExit("\\n".join(errors))
    print(f"Validated {len(files)} self-contained SVG assets.")

if __name__ == "__main__":
    validate_svg_files()
