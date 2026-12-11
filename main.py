"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one brutally honest expired-session notice to /output/entry.txt
(no trailing newline, so the file holds exactly the line's characters).

Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters.
The line below is 136 characters.
"""

import os

LINE = (
    "Your session expired while you were typing. Log in again to meet "
    "the password you changed this morning, which has already forgotten you."
)


def main():
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert LINE.strip(), "line must not be only white space"
    # The gate counts the whole file: it must be exactly one line.
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
