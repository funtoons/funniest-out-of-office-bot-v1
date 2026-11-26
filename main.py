"""The Funniest Out-of-Office entry.

Writes a single out-of-office auto-reply line to /output/entry.txt.
Deterministic, offline, standard library only.
"""

import os

ENTRY = "I'm out of office until Monday. If it's urgent, please resend it with the subject line 'I read the auto-reply and I'm sorry.'"


def main():
    # Gate: UTF-8 text of 1-140 characters, not only whitespace, single line.
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    # No trailing newline is written: the file is exactly the entry text.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
