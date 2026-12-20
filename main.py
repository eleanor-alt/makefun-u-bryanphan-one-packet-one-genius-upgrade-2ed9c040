"""Write one instant-noodle upgrade sentence to /output/entry.txt.

Standard library only, fully deterministic: the same single sentence on
every run, no input, no network, no randomness. The upgrade is one
spoonful of peanut butter whisked into the hot broth — it emulsifies
the way a satay sauce does, so a three-minute packet suddenly tastes
slow-cooked.
"""

import os

ENTRY = (
    "Whisk a heaped spoonful of peanut butter into the steaming broth until it "
    "turns glossy and satay-rich, coating every noodle in silky, "
    "salty-sweet nuttiness that tastes slow-cooked."
)

MAX_CHARS = 180


def validate(text: str) -> None:
    """Guard the gate: one sentence, one line, 1-180 characters."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing spaces")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or text[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        out_path = "./entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"chars={len(ENTRY)} bytes={len(ENTRY.encode('utf-8'))} limit={MAX_CHARS}")


if __name__ == "__main__":
    main()
