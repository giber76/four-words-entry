#!/usr/bin/env python3
"""Four Words, One Room -- The Line You Said Out Loud.

Writes exactly one line of direct speech to ``entry.txt``: a sentence
actually said out loud to a room and immediately regretted. The output is
a single line with no trailing newline, encoded as UTF-8.

The line itself is a fixed constant below; this module only decides where
the output directory lives and writes the line there unchanged.
"""
import os

LINE = "\u201cWait \u2014 you\u2019re his wife? I just spent ten minutes telling you what a nightmare he is.\u201d"


def _resolve_output_dir():
    """Return the directory the entry file goes in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def _validate_line(line):
    """Sanity-check the entry before writing: one line, no newline."""
    if not isinstance(line, str) or not line:
        raise ValueError("entry line must be a non-empty string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")


def write_entry(line, out_dir):
    """Write ``line`` verbatim to ``entry.txt`` inside ``out_dir``."""
    _validate_line(line)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return path


def main():
    write_entry(LINE, _resolve_output_dir())


if __name__ == "__main__":
    main()
