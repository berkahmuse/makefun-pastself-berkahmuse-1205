"""One line to a past self, written to /output/entry.txt."""

import os

LINE = (
    "Don't sell your only green, up 212%, to average down the red at -63%: "
    "you're not rescuing it, you're firing your winner to fund the loser "
    "— by Friday you'll own more red, no green, and a screenshot you "
    "can't open."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
