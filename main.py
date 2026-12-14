"""The alarm clock speaks for itself, and it has boundaries."""

import os

LINE = (
    "I rang for ten minutes, boss — at some point a clock has to "
    "respect itself and clock out too."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
