"""Write the one-line song-on-repeat entry to /output/entry.txt."""

import os

LINE = (
    "Bill Withers' 'Ain't No Sunshine' — 2:04, twenty-six 'I know's. "
    "In my headphones on the last bus home I count them, lose track "
    "near twenty, and press repeat to recount."
)


def main() -> None:
    # Gate: UTF-8 text, one line, 1-200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
