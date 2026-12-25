"""Deterministic-output, entry-cap, stamp-chain and continuity tests."""

import os
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import ENTRY, SHOP, STAMPS, check_limits


def test_entry():
    check_limits()
    assert SHOP in ENTRY
    assert 1 <= len(ENTRY) + 1 <= 1000
    assert len(ENTRY) <= 990
    # Three days, each: Nora asks, shop answers that thing, Nora reacts.
    assert ENTRY.count("Nora said:") == 3
    assert ENTRY.count("Shop answered:") == 3
    assert ENTRY.count("Nora thought:") == 3
    # Stamp chain BLUE -> EVENING -> GLASS, and no other capital words.
    for prev, nxt in zip(STAMPS, STAMPS[1:]):
        assert nxt[0] == prev[-1]
    assert re.findall(r"\b[A-Z]{2,}\b", ENTRY) == list(STAMPS)
    # Day 1 promise, Day 2 kept, Day 3 released by Nora herself.
    assert "until you say otherwise" in ENTRY
    assert "still behind the counter" in ENTRY
    assert "I say otherwise now" in ENTRY
    assert "small blue notebook" in ENTRY
    assert "thirty years" in ENTRY
    assert ENTRY.endswith("nothing was sold.")
    print(len(ENTRY), "chars,", len(ENTRY) + 1, "with trailing newline")


def run_once(out_dir):
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
    proc = subprocess.run(
        [sys.executable, "main.py"],
        capture_output=True,
        env=env,
        cwd=os.path.dirname(os.path.abspath(__file__)),
    )
    assert proc.returncode == 0, proc.stderr.decode()
    with open(os.path.join(out_dir, "entry.txt"), "rb") as fh:
        return proc.stdout, fh.read()


def test_deterministic_twice():
    with tempfile.TemporaryDirectory() as td:
        first = run_once(os.path.join(td, "a"))
        second = run_once(os.path.join(td, "b"))
        assert first == second, "output must be byte-identical across runs"
        assert first[0].decode().strip() == ENTRY
        assert first[1].decode() == ENTRY + "\n"
        assert len(first[1].decode()) <= 1000


if __name__ == "__main__":
    test_entry()
    test_deterministic_twice()
    print("OK")
