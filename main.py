#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — one-line entry for make.fun."""
from pathlib import Path

PRICE = "$61,420"
ENTRY = (
    f"Tomorrow BTC closes at {PRICE} — not because the charts insist, "
    "but because every dip keeps meeting a buyer braver than me."
)


def validate(entry: str) -> None:
    """Entry must be one short line that actually names the price."""
    assert "\n" not in entry
    assert len(entry) <= 199, len(entry)
    assert PRICE in entry


def main() -> None:
    validate(ENTRY)
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        out = Path("./output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
