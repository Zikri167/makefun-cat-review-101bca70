"""Deterministic entry writer for the cat-review bounty."""
import os
from pathlib import Path

ENTRY = "Pays rent for a home he leaves at dawn and crawls back to at midnight. I live here. He visits. Rent's due Friday."
OUTPUT_PATH = Path("/output/entry.txt")


def check_entry(value: str) -> str:
    if "\n" in value or "\r" in value:
        raise ValueError("entry must stay on a single line")
    if not 1 <= len(value) <= 199:
        raise ValueError("entry length out of allowed range")
    return value


def write_entry(target: Path = OUTPUT_PATH) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(check_entry(ENTRY), encoding="utf-8", newline="")


def main() -> None:
    write_entry()

if __name__ == "__main__":
    main()
