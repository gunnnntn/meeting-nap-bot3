#!/usr/bin/env python3
"""One-line excuse for dozing off in a meeting (make.fun entry).

Writes a single UTF-8 line (1-160 chars) plus a trailing newline to
/output/entry.txt, falling back to $MAKEFUN_OUTPUT_DIR/entry.txt and
then ./entry.txt for local runs.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I dozed off — I dreamed we adjourned twenty minutes ago, "
    "so I've technically been working overtime ever since."
)


def target() -> Path:
    graded = Path("/output")
    if graded.is_dir() and os.access(graded, os.W_OK):
        return graded / "entry.txt"
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path.cwd() / "entry.txt"


def main() -> None:
    # Kit gate: exactly one line of 1-160 characters, no padding.
    assert 1 <= len(LINE) <= 160
    assert LINE == LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    path = target()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
