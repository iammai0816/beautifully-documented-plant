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


def check_gate(line):
    """The sealed gate: UTF-8 text of 1 to 140 characters, not only space."""
    if not line.strip():
        raise ValueError("entry line is only white space")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry line is {len(line)} characters, gate is 140")
    return line


def main():
    check_gate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters -> {path})")


if __name__ == "__main__":
    main()
