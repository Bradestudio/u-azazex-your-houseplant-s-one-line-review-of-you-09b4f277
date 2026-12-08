"""Your Houseplant's One-Line Review of You.

Writes a single line - the performance review a houseplant would give
its caretaker, in the plant's own voice - to /output/entry.txt.

Stdlib only, no network, deterministic: every run writes the same bytes.

Why this line works: it is a performance review, so the plant judges the
caretaker the way a manager judges an employee — the watering is the
performance being reviewed ("too much, too late, all at once" is the
apology pattern), "forgave him eleven times" is the plant's patience
ledger, and "still thirsty — and somehow, still alive" is the review's
verdict: the plant survives despite the care, not because of it.
The one-line format forces all of that into a single breath, which is
what makes it read like a review instead of a complaint.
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
