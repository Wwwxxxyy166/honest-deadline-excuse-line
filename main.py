"""The Honest Excuse — one line for the boss, written to /output/entry.txt."""

import os

# Too honest to be safe, recognisable to anyone who has had a working week:
# the enjoyable tenth done thrice, the hard rest left until panic wins.
LINE = (
    "I did the fun 10% three times, avoided the hard 90% until it felt "
    "personal, and only started properly when panic finally outvoted "
    "shame — you'll have it by lunch."
)
LIMIT = 280  # competition gate: 1-280 characters


def main() -> None:
    # Gate check before writing: non-blank and inside the character limit.
    assert LINE.strip(), "entry must not be only white space"
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
