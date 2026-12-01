"""Cat Hotel Review: One Line, No Mercy — write the one-line review.

The program writes a single line to /output/entry.txt. The line is the
whole entry: a cat's one-line hotel review of its human, with the human
as the hotel staff — one concrete, countable detail (one sunbeam, zero
mice, a butler opening the door 12 times) and a sharp contrast for the
punch, in the cat's own voice.
"""

import os

LINE = (
    "The suite had one sunbeam, zero mice, and a butler who opened my "
    "door 12 times a day and still asked what I wanted."
)


def main() -> None:
    # The gate only accepts 1-159 characters of non-blank text on one line,
    # so refuse to write anything that would fail it instead of guessing.
    if not LINE.strip() or "\n" in LINE or not 1 <= len(LINE) <= 159:
        raise ValueError(
            f"entry line must be one line of 1-159 characters, got {len(LINE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
