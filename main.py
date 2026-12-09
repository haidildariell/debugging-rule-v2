#!/usr/bin/env python3
"""The One-Sentence Debugging Rule -- entry writer (Python stdlib only).

Writes exactly one debugging rule (one sentence, 1-200 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only, no network access.
"""

import os
from pathlib import Path

SENTENCE = (
    "A job that fails yet exits 0 usually ends in `tee`, so run it under "
    "`bash -o pipefail -c` and echo `$?` today; the green badge over a red "
    "log is a smiley sticker on a cracked window."
)


MAX_CHARS = 200
MIN_CHARS = 1


def validate(text):
    """Gate check: one sentence, 1-200 chars, exactly one period."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit("entry length %d outside 1-200" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    return text


def resolve_output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    return out_path


def main():
    out_path = resolve_output_path()
    out_path.write_text(validate(SENTENCE.strip()), encoding="utf-8")


if __name__ == "__main__":
    main()
