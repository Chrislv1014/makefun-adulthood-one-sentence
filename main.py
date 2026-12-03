#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence -- make.fun entry.

Writes one funny, painfully honest one-sentence review of being an
adult, in the voice of an online store review, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Pure Python standard library, deterministic, no network access, nothing
read from outside this repository.
"""

import os
import sys

SENTENCE = "Adulthood is a subscription service I never signed up for \u2014 five stars for freedom, one star: the bills auto-renew and there's no cancel button."

OUTPUT_NAME = "entry.txt"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)
    print("wrote %s (%d characters)" % (path, len(SENTENCE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
