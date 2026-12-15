"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short funny line -- the text an alarm clock would send its
owner at 5 A.M. -- to /output/entry.txt for the judge.
"""

import os

LINE = (
    "5:00 A.M. Your running shoes have waited by the door since Tuesday; "
    "they now tell the other shoes it's not happening."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
