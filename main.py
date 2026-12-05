"""Emit the past-self warning as a single validated text line.

The program is deliberately deterministic: the same sentence is
checked and stored on every invocation, with no input, clock,
randomness, or network access involved in the result.
"""

from pathlib import Path

DESTINATION = Path("/output/entry.txt")
CHARACTER_LIMIT = 280

LINE = (
    "Don't sell your only green, up 212%, to average down the red at -63%: "
    "you're not rescuing it, you're firing your winner to fund the loser "
    "— by Friday you'll own more red, no green, and a screenshot you "
    "can't open."
)


def validate(candidate: str) -> str:
    """Return the candidate unchanged, or reject a malformed warning."""
    if not candidate.strip():
        raise ValueError("the warning must not be blank")
    if len(candidate) > CHARACTER_LIMIT:
        raise ValueError("the warning exceeds the character limit")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("the warning must stay on one line")
    return candidate


def store(candidate: str, destination: Path = DESTINATION) -> Path:
    """Create the output directory and persist the validated sentence."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(validate(candidate) + "\n", encoding="utf-8")
    return destination


def measured_length(candidate: str = LINE) -> int:
    """Count characters exactly as the one-line gate will count them."""
    return len(validate(candidate))


def run() -> Path:
    """Write the fixed warning to its destination and report the path."""
    if measured_length() > CHARACTER_LIMIT:
        raise ValueError("refusing to store an overlong warning")
    return store(LINE)


if __name__ == "__main__":
    run()
