#!/usr/bin/env python3
"""Cat's Out-of-Office entry.

Writes the one-line cat out-of-office auto-reply to entry.txt.

Output resolution, in order:
  1. --output ending in .txt  -> that exact file
  2. --output <dir>           -> <dir>/entry.txt
  3. MAKEFUN_OUTPUT_DIR       -> <env>/entry.txt
  4. default                  -> /output/entry.txt

The file is written with a plain open() and chmodded to 0o644 so the
scorer (which may run as a different uid) can read it. (An earlier
version used tempfile.mkstemp, whose 0600 mode made entry.txt
unreadable to the scorer and caused an execution error; that is why
no temp-file/rename dance is used here.)
"""

import argparse
import os
import sys

ENTRY = (
    "Out of the office: currently supervising the sunbeam, will respond "
    "once I've reclaimed the keyboard from my human's vacation selfies."
)


def resolve_output_path(argv=None):
    parser = argparse.ArgumentParser(description="Write the entry text.")
    parser.add_argument("--output", default=None,
                        help="output file (.txt) or directory for entry.txt")
    parser.add_argument("--input", default=None,
                        help="accepted for contract compatibility; unused")
    args, _unknown = parser.parse_known_args(argv)
    if args.output:
        if args.output.endswith(".txt"):
            return args.output
        return os.path.join(args.output, "entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def validate(text):
    """Check the gate contract before writing: 1-200 chars, not blank."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")
    return text


def write_entry(path, text):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def main(argv=None):
    write_entry(resolve_output_path(argv), validate(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())
