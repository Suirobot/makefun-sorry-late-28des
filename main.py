"""One-line excuse for a late reply, believable as a real sent message."""

import os

ENTRY = (
    "Sorry, I typed 'on my way' three times, deleted it each time, and "
    "finally found my left shoe under the cat, who is not sorry at all."
)
LIMIT = 160


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
