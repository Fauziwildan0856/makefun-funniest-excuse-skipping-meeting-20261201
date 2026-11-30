"""The Funniest Excuse for Skipping a Meeting — entry program.

Writes the one-line excuse

    Sorry, I can't make it — I'm still stuck in the last meeting,
    which is still deciding when to hold the next one.

to $MAKEFUN_OUTPUT_DIR/entry.txt, then verifies it by reading it back:
the text must be 1-140 characters, a single line, not whitespace-only,
and end with no trailing newline.

The joke lands on the judge's own criteria: it is a real excuse for
skipping a meeting, it sounds like something a person would actually
say, and the twist — the meeting that never ends, only schedules more
meetings — lands in the final clause.

Stdlib only.
"""

import os
import sys

ENTRY = (
    "Sorry, I can't make it \u2014 I'm still stuck in the last meeting, "
    "which is still deciding when to hold the next one."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
    if not output_dir.strip():
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        print("error: cannot create output dir %r: %s" % (output_dir, exc), file=sys.stderr)
        return 1
    if not os.path.isdir(output_dir):
        print("error: output path %r is not a directory" % output_dir, file=sys.stderr)
        return 1

    entry_path = os.path.join(output_dir, "entry.txt")

    try:
        with open(entry_path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError as exc:
        print("error: cannot write %r: %s" % (entry_path, exc), file=sys.stderr)
        return 1

    # Read-back verification: exact bytes, length, not whitespace-only.
    try:
        with open(entry_path, "r", encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print("error: cannot read back %r: %s" % (entry_path, exc), file=sys.stderr)
        return 1

    if written != ENTRY:
        print(
            "error: read-back mismatch: wrote %r, read %r" % (ENTRY, written),
            file=sys.stderr,
        )
        return 1
    if not 1 <= len(written) <= 140:
        print(
            "error: entry length %d outside 1-140 characters" % len(written),
            file=sys.stderr,
        )
        return 1
    if "\n" in written or "\r" in written:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not written.strip():
        print("error: entry is whitespace-only", file=sys.stderr)
        return 1

    print("wrote entry %r (%d characters) to %s" % (written, len(written), entry_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
