"""Bitcoin Next Friday: One Number, One Reason.

Writes exactly one line to /output/entry.txt: an exact Bitcoin
USD call for Friday 18 December 2026 and the single reason
behind it.
"""

import os

LINE = (
    "$46,840 Friday, Dec 18: $51,000 max pain is 12% away, too "
    "far for Deribit's $1.53B expiry to pull, so hedging only "
    "drags BTC toward the $47,000 cluster."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def check_line(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")


def main() -> None:
    check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
