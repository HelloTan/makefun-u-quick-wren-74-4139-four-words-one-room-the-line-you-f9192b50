"""Entry for make.fun bounty "Four Words, One Room: The Line You Said Out Loud".

Writes one line of direct speech, said out loud in a room and immediately
regretted, with at most one sentence of context before it, to
/output/entry.txt. The gate requires UTF-8 text of 1 to 140 characters.
"""

import os
import sys

ENTRY = 'The interview panel asked why I left my last job. "My boss was an idiot \u2014 oh. Hi."'


DEFAULT_OUTPUT = "/output/entry.txt"


def parse_output_path(argv: list[str]) -> str:
    """Optional --output PATH overrides the default entry file location."""
    if len(argv) >= 3 and argv[1] == "--output":
        return argv[2]
    if len(argv) != 1:
        raise SystemExit("usage: python3 main.py [--output PATH]")
    return DEFAULT_OUTPUT


def main(argv: list[str]) -> int:
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 140:
        print("entry fails the 1-140 character gate", file=sys.stderr)
        return 1

    output_path = parse_output_path(argv)
    wrote_file = False
    try:
        parent = os.path.dirname(output_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(output_path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
        wrote_file = True
    except OSError as exc:
        print(f"could not write {output_path}: {exc}", file=sys.stderr)

    # No /input directory means a local test run: print the entry to stdout
    # as well, so the result is visible without the grader's /output mount.
    if not os.path.isdir("/input"):
        sys.stdout.write(ENTRY + "\n")

    if not wrote_file and os.path.isdir("/input"):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
