"""What Your Smart Fridge Judges You For at 2 AM.

Entry for the make.fun competition
u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.

Writes exactly one sentence -- the message a smart fridge would send to
the family group chat after watching someone open its door for the fourth
time at 2 AM -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set), then reads it back and verifies the gate: valid UTF-8,
1-180 characters, not only whitespace, exactly one line.

Python 3, stdlib only, deterministic, no network, no secrets.
"""

import hashlib
import os
import sys

MAX_CHARS = 180

LINE = (
    "Fourth time at 2 AM and all you did was stand in my light and stare "
    "\u2014 I've seen ghosts with better snack plans."
)


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main():
    text = LINE
    assert 1 <= len(text) <= MAX_CHARS, "line outside 1-180 char gate"
    assert text.strip(), "line is only whitespace"
    assert "\n" not in text, "line must be a single line"
    # Exactly one sentence: a single terminal full stop, no other
    # sentence-ending punctuation mid-line.
    assert text.count(".") == 1 and text.endswith("."), \
        "line must be exactly one sentence"

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Read back and verify the gate on the bytes actually written.
    with open(path, "rb") as f:
        raw = f.read()
    decoded = raw.decode("utf-8")
    body = decoded.rstrip("\n")
    assert body == text, "written text does not match the line"
    assert 1 <= len(body) <= MAX_CHARS, "written text outside gate"
    assert body.strip(), "written text is only whitespace"
    assert "\n" not in body, "written text is not a single line"
    assert body.count(".") == 1 and body.endswith("."), \
        "written text is not exactly one sentence"

    digest = hashlib.sha256(raw).hexdigest()
    print(f"wrote {path}: {len(body)} chars, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
