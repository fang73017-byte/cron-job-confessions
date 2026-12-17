"""Cron Job Confessions entry.

Writes a one-line confession (<= 140 characters) to /output/entry.txt
in UTF-8, as required by the competition.
"""

import os

ENTRY = "I set it to monthly, but I typed * * * * * because past-me thought stars meant 'important'."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
