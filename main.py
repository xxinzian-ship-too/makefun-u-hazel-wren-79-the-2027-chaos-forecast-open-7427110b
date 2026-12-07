#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open - make.fun program/v1 entry.

Writes one line of text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
for local checks). Runs on Python 3.13, standard library only; no network.
The gate runs before anything is written: a blank text, an embedded newline,
a text over the character limit, or a text that is not valid UTF-8 fails loudly
with a clear message and a non-zero exit instead of leaving a bad file behind.
"""
import os
import sys
from pathlib import Path

# The forecast is three quotable specifics — a price, a queue, a sigh — and
# the punchline is a neighbour comparing the bread line to his pension: the
# chaos is believable because every number in it is an everyday one.
TEXT = "2027: eggs hit $14 a dozen, the bread queue starts at 5 a.m., and your neighbour sighs, 'At least the line moves faster than my pension.'"
MAX_CHARS = 140
OUT_NAME = "entry.txt"


def gate_error(text):
    """Return the gate violation as a message, or None when the text is fine."""
    if not text.strip():
        return "gate: text is empty or only whitespace"
    if "\n" in text or "\r" in text:
        return "gate: text must be a single line, no embedded newlines"
    if len(text) > MAX_CHARS:
        return f"gate: text is {len(text)} characters, over the {MAX_CHARS} limit"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"gate: text is not valid UTF-8: {exc}"
    return None


def main() -> int:
    error = gate_error(TEXT)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / OUT_NAME
    tmp_path = path.with_suffix(".txt.tmp")
    tmp_path.write_text(TEXT + "\n", encoding="utf-8", newline="\n")
    tmp_path.chmod(0o644)
    tmp_path.replace(path)
    print(f"wrote {path} ({len(TEXT)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
