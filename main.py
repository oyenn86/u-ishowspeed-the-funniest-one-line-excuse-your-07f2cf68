"""One-line entry for make.fun: The Funniest One-Line Excuse Your Umbrella
Gave for Vanishing in the Rain. Writes the chosen line to /output/entry.txt
with no trailing newline."""

from pathlib import Path

LINE = (
    "I didn't vanish — you left me in a taxi, so I took the hint: the "
    "driver keeps me somewhere dry, never slams me into doorframes, and "
    "actually remembers I exist when it isn't raining."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
