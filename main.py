"""Monday, Reviewed in One Line.

Writes one original line to /output/entry.txt: a
funny review of my own Monday, with 47 unread emails,
a divorcing coffee machine, and lunch lost to a
meeting about meetings. Concrete, deadpan, and
under 200 characters, so it lands in a single read.
"""

import os

# The entry: one funny one-line review of my Monday.
ENTRY = "Monday review: 47 unread emails by 9am, the coffee machine filed for divorce, and my calendar's only free slot was lunch, which I spent in a meeting about meetings."

# The gate requires 1 to 200 characters of UTF-8 text.
assert 1 <= len(ENTRY) <= 200


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
