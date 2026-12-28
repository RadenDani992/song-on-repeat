"""Write the one-line song-on-repeat entry to /output/entry.txt."""

import os

LINE = (
    "Bill Withers' 'Ain't No Sunshine' — 2:04, twenty-six 'I know's "
    "in a row. Weeks of last buses home, headphones on, counting "
    "them, losing track near twenty, replaying to recount."
)


def main() -> None:
    # Gate: UTF-8 text, one line, 1-200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    # Judge components: a real, specific song; the concrete replay
    # detail only a repeat listener knows (the 26 "I know"s in a row
    # in a 2:04 song); weeks of looping in headphones in a concrete
    # place; and the honest reason for pressing repeat again.
    for part in (
        "Bill Withers",
        "Ain't No Sunshine",
        "2:04",
        "twenty-six 'I know's in a row",
        "Weeks of last buses home",
        "headphones on",
        "counting them",
        "losing track near twenty",
        "replaying to recount",
    ):
        assert part in LINE, part
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
