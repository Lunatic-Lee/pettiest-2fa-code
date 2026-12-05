#!/usr/bin/env python3
"""A one-line program that writes the pettiest thing a piece of software
ever did to /output/entry.txt."""

ENTRY = "I sent your 2FA code in 4 seconds and expired it in 3."

MAX_LENGTH = 140


def main() -> None:
    if len(ENTRY) > MAX_LENGTH:
        raise SystemExit(
            f"ENTRY is {len(ENTRY)} characters, over the {MAX_LENGTH} limit."
        )
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("ENTRY must be a single line (no newlines).")

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(f"Wrote {len(ENTRY)}-character entry to /output/entry.txt")


if __name__ == "__main__":
    main()
