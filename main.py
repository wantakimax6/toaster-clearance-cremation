#!/usr/bin/env python3
"""Write the toaster's one-line excuse to the grader output directory."""

import os
from pathlib import Path

ENTRY = (
    "I still wear the $4 thrift-store sticker you never peeled off my cord, "
    "so forgive me if your sourdough got the full clearance-rack cremation."
)


def validate(entry: str) -> None:
    """Enforce the published gate: one English line, 1-160 characters."""
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(entry)}")
    if entry != entry.strip() or not entry.strip():
        raise ValueError("entry must not be blank or padded with whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if entry.startswith(('"', "'")) and entry.endswith(('"', "'")):
        raise ValueError("entry must not be wrapped in quotation marks")
    if not entry.isascii():
        raise ValueError("entry must be plain English text")
    if " I " not in f" {entry} " and not entry.startswith("I "):
        raise ValueError("entry must speak in the toaster's first-person voice")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
