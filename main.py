#!/usr/bin/env python3
"""Reusable studio product-photo prompt formula plus one filled example.

Writes the entry text to $OUTPUT_DIR/entry.txt (default /output/entry.txt)
and echoes it to stdout. Deterministic: no network, no randomness.
"""

import os

FORMULA = (
    "FORMULA: Studio e-commerce photo: [product/color/material], hero item "
    "filling 70% frame, centered on [background: seamless matte "
    "white/pastel]; [lighting: big softbox 45° left, soft fill, rim "
    "light]; [angle: eye-level/30° three-quarter]; [lens: 85mm, f/8, "
    "sharp label]; [style: photoreal premium-minimal, true color, soft "
    "shadow]; [prop: one scale prop/none]; square crop, wide margins; "
    "no hands/text/logos/clutter/warping."
)

EXAMPLE = (
    "EXAMPLE: Studio e-commerce photo: speckled sage stoneware mug, hero "
    "item filling 70% frame, centered on seamless warm ivory; big softbox "
    "45° left, soft fill, rim light; eye-level; 85mm, f/8, crisp detail; "
    "photoreal premium-minimal, true color, soft shadow; three coffee "
    "beans for scale; square crop, wide margins; no "
    "hands/text/logos/clutter/warping."
)

ENTRY = FORMULA + "\n" + EXAMPLE


def check_limits(text: str) -> None:
    words = len(text.split())
    if words >= 120:
        raise ValueError(f"entry is {words} words; the brief asks under 120")
    if not 1 <= len(text) <= 780:
        raise ValueError(f"entry is {len(text)} characters; gate allows 1-780")


def main() -> None:
    check_limits(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
