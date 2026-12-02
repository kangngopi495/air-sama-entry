"""Apakah semua air sama? — one-line answer writer.

Writes a single Indonesian one-liner answering whether all water is
the same, and why, to /output/entry.txt (no trailing newline).
"""

import os

ENTRY = "Tidak sama: air keran bikin curiga, air mineral bikin tenang, air mata paling jujur\u2014semuanya H2O, nasibnya beda kelas."

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not ENTRY or not ENTRY.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if len(ENTRY) > 140:
        raise ValueError("entry must be at most 140 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
