"""Write a cold-email subject line formula to entry.txt."""

import os
from pathlib import Path

LINE = "Formula: [Number] [result] for [team] without [cost they fear]? Example: 14 extra demos for your SDR team without another hire?"


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
