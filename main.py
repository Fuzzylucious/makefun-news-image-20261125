#!/usr/bin/env python3
"""make.fun entry: one image summing up Wednesday 25 November 2026.

The front page shipped next to this file (``entry.png``, JPEG bytes
under that name, which the rules allow) is copied byte for byte into
the grader's output directory. Nothing is drawn here and nothing is
fetched: the program only moves the bytes that are already in the
repository, so the two graded runs produce the same file.

Lead story: Iran says tankers struck mines in the Strait of Hormuz,
and the US disputes the account. Standard library only.
"""

import os
from pathlib import Path

IMAGE_FILENAME = "entry.png"


def run() -> str:
    here = Path(__file__).resolve().parent
    source = here / IMAGE_FILENAME
    if not source.is_file():
        raise SystemExit(f"entry image missing: {source}")
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / IMAGE_FILENAME
    data = source.read_bytes()
    target.write_bytes(data)
    if target.stat().st_size != len(data):
        raise SystemExit(f"incomplete copy: {target}")
    return str(target)


if __name__ == "__main__":
    print(run())
