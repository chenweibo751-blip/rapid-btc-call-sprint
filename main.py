#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry.

Writes one committed line calling where Bitcoin goes next, after the
drop below $46,000, to /output/entry.txt (UTF-8, 1-160 characters).

Grounded on the CoinGecko spot price of $43,960 at 2026-12-05 10:40 CST:
Bitcoin is down sharply on the week, so the call is a final flush to the
$40,000 round number over the weekend as forced selling exhausts itself,
then a reclaim of $48,000 next week on the read that the move was a
leverage unwind, not a broken bull market.
"""

import os

SENTENCE = (
    "Bitcoin flushes to $40,000 this weekend as selling exhausts itself, "
    "then reclaims $48,000 next week \u2014 a leverage unwind, "
    "not a broken bull market."
)


def main() -> None:
    # Competition gate: the entry must be a single line of 1-160
    # characters. Fail loudly here, at run time, rather than silently
    # writing an entry the judge would reject for length.
    assert 1 <= len(SENTENCE) <= 160, (
        f"entry must be 1-160 characters, got {len(SENTENCE)}"
    )
    os.umask(0o022)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    # Do NOT chmod the output dir itself: in the grader it is a
    # root-owned mount, and chmod on it fails EPERM (exit 1). The dir
    # is already world-writable; only chmod the file we create below.
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
