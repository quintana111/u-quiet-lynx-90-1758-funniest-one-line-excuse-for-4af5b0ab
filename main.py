"""Funniest One-Line Excuse for Being Late.

Writes the single-line excuse to the grader-provided output path.
Deterministic, stdlib only, no network, no clock, no randomness.
"""

import os
import sys

ENTRY = (
    "My alarm went off, I snoozed it, and then my bed filed a "
    "formal complaint with gravity \u2014 I lost the case and stayed."
)

ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_PATH = "/output/entry.txt"
MAX_ENTRY_CHARS = 200
OUTPUT_ENCODING = "utf-8"


def validate_entry():
    """Check the entry fits the competition gate: one line, 1-200 chars."""
    if not ENTRY or len(ENTRY) > MAX_ENTRY_CHARS or "\n" in ENTRY:
        raise RuntimeError("entry does not fit the competition gate")


def ensure_parent_dir(path):
    """Create the parent directory of path if it does not exist."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    return path


def argv_output_dir():
    """Resolve the output directory from argv, if one is given."""
    if len(sys.argv) > 2 and os.path.isdir(sys.argv[2]):
        return sys.argv[2]
    if len(sys.argv) > 1 and os.path.isdir(sys.argv[1]):
        return sys.argv[1]
    return None


def resolve_output_path():
    """Resolve the output file path the grader's way."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, ENTRY_FILENAME)
    dir_from_argv = argv_output_dir()
    if dir_from_argv is not None:
        return os.path.join(dir_from_argv, ENTRY_FILENAME)
    if len(sys.argv) > 1:
        return sys.argv[1]
    return DEFAULT_OUTPUT_PATH


def main():
    validate_entry()
    path = resolve_output_path()
    ensure_parent_dir(path)
    with open(path, "w", encoding=OUTPUT_ENCODING, newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding=OUTPUT_ENCODING, newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("output verification failed")


if __name__ == "__main__":
    main()
