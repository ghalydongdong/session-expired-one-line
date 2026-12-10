#!/usr/bin/env python3
"""Entry for make.fun's "Your Session Has Expired: The One-Line Version
That Hurts".

Writes exactly one line to /output/entry.txt: the session-expired notice,
rewritten as funny and as painful as possible. Gate: 1-199 characters.
"""

import os

ENTRY = (
    "Your session has expired. Everything you typed for the last forty "
    "minutes is gone; the login page kept only your shame. Please sign in "
    "again — with the password you swore you'd remember."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
