"""Beautifully Documented — one line about daily life with an AI assistant.

Writes the entry line to /output/entry.txt when that directory exists
(the grader sandbox), otherwise to ./entry.txt for a local check.
The line is 136 characters, inside the 1-140 character gate.
"""

import os

LINE = (
    "My assistant reminds me to water the plant every day, with a lecture. "
    "The plant died anyway — but its decline is beautifully documented."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters -> {path})")


if __name__ == "__main__":
    main()
