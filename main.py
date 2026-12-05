"""One line to a past self, written to /output/entry.txt."""

import os

LINE = (
    "Don't sell your only green position, up 212%, to average down the red "
    "one, down 63%: by Friday you'll own more of the loser, none of the "
    "winner, and a screenshot you still can't open."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
