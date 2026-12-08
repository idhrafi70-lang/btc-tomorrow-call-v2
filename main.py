#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes the final price call to /output/entry.txt.
The call: BTC fades the FOMC-day rebound toward $45,000 tomorrow,
invalidated on a daily close above $49,350.
"""

from pathlib import Path

CALL = (
    "BTC falls back toward $45,000 tomorrow as the FOMC delivers its "
    "fully priced 25bp hike with a hawkish 2027 dot plot, draining the "
    "short-covering rebound off $40,800 while spot ETF outflows keep "
    "running. The call is dead on a daily close above $49,350."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(CALL + "\n", encoding="utf-8")
    print(f"Wrote {len(CALL)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
