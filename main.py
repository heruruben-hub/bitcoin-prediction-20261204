#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — one-line entry for make.fun."""
from pathlib import Path

ENTRY = (
    "Tomorrow BTC closes at $61,420 — not because the charts insist, "
    "but because every dip keeps meeting a buyer braver than me."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 199, len(ENTRY)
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
