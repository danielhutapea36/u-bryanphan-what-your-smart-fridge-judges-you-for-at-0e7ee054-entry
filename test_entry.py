"""Tests for the smart-fridge one-liner entry (stdlib only).

Run: python3 test_entry.py
"""

import hashlib
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(HERE, "main.py")
MAX_CHARS = 180


def run_main(out_dir):
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
    result = subprocess.run(
        [sys.executable, "-P", "-s", MAIN],
        env=env, capture_output=True, text=True, timeout=30,
    )
    assert result.returncode == 0, f"main.py failed: {result.stderr}"
    with open(os.path.join(out_dir, "entry.txt"), "rb") as f:
        return f.read()


def test_determinism():
    with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
        raw1 = run_main(d1)
        raw2 = run_main(d2)
    assert raw1 == raw2, "two runs differ"
    digest = hashlib.sha256(raw1).hexdigest()
    print(f"PASS test_determinism (sha256 {digest})")


def test_gate():
    with tempfile.TemporaryDirectory() as d:
        raw = run_main(d)
    text = raw.decode("utf-8")  # raises on invalid UTF-8
    body = text.rstrip("\n")
    assert 1 <= len(body) <= MAX_CHARS, f"gate: {len(body)} chars"
    assert body.strip(), "gate: only whitespace"
    print(f"PASS test_gate ({len(body)} chars, valid UTF-8)")


def test_single_line_single_sentence():
    with tempfile.TemporaryDirectory() as d:
        raw = run_main(d)
    body = raw.decode("utf-8").rstrip("\n")
    assert "\n" not in body, "not a single line"
    assert body.count(".") == 1 and body.endswith("."), \
        "not exactly one sentence"
    print("PASS test_single_line_single_sentence")


def test_output_path_respected():
    with tempfile.TemporaryDirectory() as d:
        custom = os.path.join(d, "custom-out")
        raw = run_main(custom)
        assert os.path.isfile(os.path.join(custom, "entry.txt"))
        assert raw.decode("utf-8").strip().startswith("Fourth time at 2 AM")
    print("PASS test_output_path_respected")


def test_premise_keywords():
    with tempfile.TemporaryDirectory() as d:
        raw = run_main(d)
    body = raw.decode("utf-8")
    for token in ("Fourth", "2 AM"):
        assert token in body, f"premise token missing: {token}"
    print("PASS test_premise_keywords")


if __name__ == "__main__":
    tests = [
        test_determinism,
        test_gate,
        test_single_line_single_sentence,
        test_output_path_respected,
        test_premise_keywords,
    ]
    for test in tests:
        test()
    print(f"{len(tests)}/{len(tests)} tests passed")
