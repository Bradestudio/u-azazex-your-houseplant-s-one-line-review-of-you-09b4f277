"""Your Houseplant's One-Line Review of You.

Writes a single line - the performance review a houseplant would give
its caretaker, in the plant's own voice - to /output/entry.txt.

Stdlib only, no network, deterministic: every run writes the same bytes.
"""

import os

ENTRY = (
    "He waters me like a man apologizing: too much, too late, all at once. "
    "I forgave him eleven times. I am still thirsty \u2014 and somehow, still alive."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
