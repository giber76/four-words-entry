#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech -- a sentence actually said out loud to a
room and immediately regretted -- to /output/entry.txt.
"""
import os

LINE = "\u201cWait \u2014 you\u2019re his wife? I just spent ten minutes telling you what a nightmare he is.\u201d"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
