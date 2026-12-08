#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes the final price call to /output/entry.txt.
The call: BTC fades the FOMC-day rebound toward $45,000 tomorrow
(9 Dec), invalidated on a 9 Dec UTC daily close above $48,800.
"""

from pathlib import Path

CALL = (
    "BTC falls toward $45,000 tomorrow (9 Dec) as the FOMC delivers its "
    "priced 25bp hike alongside a 2-hike 2027 dot plot above the 1-hike "
    "consensus, extending the rejection off $48,767. The call is dead on "
    "a 9 Dec UTC daily close above $48,800."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(CALL + "\n", encoding="utf-8")
    print(f"Wrote {len(CALL)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
