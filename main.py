"""DIAL TONE — Pitch a Game in One Line (make.fun).

Reads entry.txt next to this file, validates the bounty gate
(UTF-8 text, 1 to 140 characters, not only whitespace, single line),
and writes it byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output).

Python standard library only.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 140


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.txt"
    try:
        text = src.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"error: cannot read entry.txt: {exc}", file=sys.stderr)
        return 1

    # Gate: 1 to 140 characters, not only whitespace, single line.
    if not text or text.strip() == "":
        print("error: entry.txt is empty or only whitespace", file=sys.stderr)
        return 1
    if text != text.strip():
        print(
            "error: entry.txt must not have leading or trailing whitespace",
            file=sys.stderr,
        )
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry.txt is {len(text)} characters, over the 140 limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry.txt must be a single line", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
