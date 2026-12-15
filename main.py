"""Entry for make.fun competition: The Honest Excuse."""

ENTRY = "I did the fun 10% three times, avoided the hard 90% until it felt personal, and only started properly when panic finally outvoted shame — you'll have it by lunch."
MAX_CHARS = 280


def validate():
    if not ENTRY.strip():
        raise ValueError("Entry must not be only white space")
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters: {len(ENTRY)}")


def main():
    import os

    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
