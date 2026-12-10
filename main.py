"""Your Session Has Expired entry.

One line, at most 199 characters, written to
/output/entry.txt when that folder exists, otherwise to a
local output/ folder beside this file.
The timing is the joke: three seconds too late,
and everything typed goes with the session.
"""

import os

LINE = (
    "Your session expired three seconds before you hit submit. "
    "So did everything you typed."
)


def validate(text):
    assert text.strip() == text
    assert "\n" not in text
    assert 1 <= len(text) <= 199
    return text


def target_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    line = validate(LINE)
    with open(target_path(), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
