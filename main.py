#!/usr/bin/env python3
"""Write one funny, realistic one-line prediction about the world in 2030."""

import os
from pathlib import Path

LINE = (
    "In 2030, your cat's smart feeder will rate you \"needs "
    "improvement\" for serving breakfast three minutes late."
)


def main() -> None:
    text = LINE + "\n"
    assert 1 <= len(text) <= 160, len(text)
    assert text.count("\n") == 1 and text.endswith("\n")
    assert text == LINE + "\n" and len(text) == 109

    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
