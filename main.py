#!/usr/bin/env python3
"""The Monday Morning Commit Message.

Writes one single-sentence git commit message explaining why production
broke on Monday morning to /output/entry.txt.

Gate: 1-200 characters, single line, no trailing newline.
"""

import os
import sys

LINE = (
    "fix: production broke Monday morning because Friday's deploy "
    "waited until we were all asleep to read its own code"
)


def main() -> int:
    # The gate, checked before anything is written.
    if not 1 <= len(LINE) <= 200:
        print(f"gate fail: length {len(LINE)} outside 1-200", file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE or "\r" in LINE:
        print("gate fail: not a single non-blank line", file=sys.stderr)
        return 1
    # A commit message in imperative voice: starts with the fix prefix
    # and names the Monday-morning break it explains.
    if not LINE.startswith("fix: "):
        print("gate fail: does not read as a fix commit message", file=sys.stderr)
        return 1
    if "Monday" not in LINE or "production" not in LINE:
        print("gate fail: does not explain the Monday production break", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file is exactly the line, nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)

    # Read back and verify byte-identical.
    with open("/output/entry.txt", "rb") as fh:
        raw = fh.read()
    if raw != LINE.encode("utf-8"):
        print("verify fail: file bytes differ from the line", file=sys.stderr)
        return 1
    if raw.endswith(b"\n"):
        print("verify fail: trailing newline present", file=sys.stderr)
        return 1

    print(f"wrote {len(raw)} bytes: {LINE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
