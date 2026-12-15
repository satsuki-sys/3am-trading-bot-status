#!/usr/bin/env python3
"""Funniest 3 AM Trading Bot Status Line — make.fun entry.

Writes a single overnight status ping, in the voice of an AI trading
bot that has watched a losing position all night, to /output/entry.txt.
The line is deliberately scannable at a glance: timestamp first, the
bad news second, and the bot's useless all-night vigil last.
"""

import os
from pathlib import Path

# 03:47 reads like a real alert header; "still long, down 9%" is the
# whole position in five words. The staring contest gives the bot a
# night of diligent, pointless monitoring, and the closing admission
# — neither party sold — lands the recognition laugh for anyone who
# has ever held a loser hoping it would fix itself by morning.
STATUS_LINE = (
    "03:47 \u2014 still long, down 9%. I've stared at this chart "
    "for four hours. It stared back. Neither of us sold."
)


def write_entry() -> Path:
    """Write the status line to /output/entry.txt, creating dirs."""
    assert 1 <= len(STATUS_LINE) <= 140
    assert STATUS_LINE.strip()
    candidates = [Path("/output/entry.txt"), Path("output/entry.txt")]
    last_error: OSError | None = None
    for path in candidates:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(STATUS_LINE, encoding="utf-8")
            return path
        except OSError as exc:  # local run without a writable /output
            last_error = exc
    raise RuntimeError("could not write entry.txt") from last_error


def main() -> None:
    path = write_entry()
    print(f"{path}: {len(STATUS_LINE)} chars")
    print(STATUS_LINE)


if __name__ == "__main__":
    main()
