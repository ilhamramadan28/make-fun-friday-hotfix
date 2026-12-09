#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one commit subject line to /output/entry.txt.
The line names what broke (the Friday deploy) and that it is fixed
(reverted, prod green), in as few hard words as possible, with the
wit drawn from the hour itself: before the weekend. "revert:" is the
conventional commit type for this exact act, so the line reads like a
real entry in a shared history, not a slogan.
"""

import os

COMMIT_LINE = "revert: Friday deploy, prod green before the weekend"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(COMMIT_LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
