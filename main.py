"""Cat's Out-of-Office: the auto-reply a cat sets while its owner vacations."""

import os

ENTRY = (
    "Hi, Ben's on vacation; I'm his cat, and he replaced himself with a feeder "
    "that drops exactly 40 grams at 7 a.m. — punctual, generous, and still "
    "the worst lap I've ever sat on."
)


def main() -> None:
    # The gate reads /output/entry.txt as UTF-8, 1-200 characters, one line.
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
