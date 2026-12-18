#!/usr/bin/env python3
"""Cat's Out-of-Office entry.

Writes the one-line auto-reply to entry.txt in the output directory.
Output directory resolution, in order:
  1. --output <dir> command-line argument
  2. MAKEFUN_OUTPUT_DIR environment variable
  3. /output (the grader default)
"""

import argparse
import os
import sys
import tempfile

ENTRY = (
    "Out of the office: currently supervising the sunbeam, will respond "
    "once I've reclaimed the keyboard from my human's vacation selfies."
)


def output_dir(argv=None):
    parser = argparse.ArgumentParser(description="Write the entry text.")
    parser.add_argument("--output", default=None,
                        help="directory to write entry.txt into")
    parser.add_argument("--input", default=None,
                        help="accepted for contract compatibility; unused")
    args, _unknown = parser.parse_known_args(argv)
    if args.output:
        return args.output
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def validate(text):
    """Check the gate contract before writing: 1-200 chars, not blank."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def write_atomically(directory, text):
    """Write entry.txt via a temp file in the same directory + rename,
    so a reader never sees a half-written entry."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-",
                                    suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    return path


def main(argv=None):
    write_atomically(output_dir(argv), validate(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())
