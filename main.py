#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — Make.fun entry.

Writes a single one-line pitch to /output/entry.txt.
The pitch: a named made-up object (the HydroPhobe Towel) with a plain
everyday job (drying you off) that it fails to improve, because it is
fully waterproof and never absorbs a drop. Revision pass: cut the
explanatory middle ("while it stays perfect forever" -> "it stays
immaculate forever"), turned the warehouse line into a deadpan fragment
and closed on the single desperate word "Please." — the strongest beat
last, nothing explained after it.
"""

import os

LINE = "Investors: the HydroPhobe Towel — fully waterproof, never absorbs a drop; you air-dry for an hour, it stays immaculate forever. Forty thousand in a warehouse. Please."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
