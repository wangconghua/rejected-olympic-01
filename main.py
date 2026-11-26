"""One-line rejected Olympic sport.

Writes one funny single-line sport the Olympics rejected (at most
200 characters) to the entry output file.
"""

import os

ENTRY_LINE = "Synchronised queueing: four athletes stand in line for the same till, judged on patience, posture, and who sighs loudest."

DEFAULT_OUTPUT = "/output/entry.txt"


def check_single_line(text):
    """Return True if the text is exactly one line."""
    return "\n" not in text and "\r" not in text


def check_length(text, minimum=1, maximum=200):
    """Return True if the text length is within [minimum, maximum]."""
    return minimum <= len(text) <= maximum


def check_not_blank(text):
    """Return True if the text is not only whitespace."""
    return bool(text.strip())

def check_names_an_event(text):
    """Return True if the line names the event before describing it."""
    return ":" in text and len(text.split(":", 1)[0].split()) <= 4


def check_no_surrounding_whitespace(text):
    """Return True if the text has no leading or trailing whitespace."""
    return text == text.strip()


def validate(text):
    """Validate the entry line: single line, 1-200 chars, names an event."""
    if not check_single_line(text):
        raise ValueError("entry must be a single line")
    if not check_length(text):
        raise ValueError("entry must be 1 to 200 characters")
    if not check_not_blank(text):
        raise ValueError("entry must not be blank")
    if not check_names_an_event(text):
        raise ValueError("entry must name the rejected event")
    if not check_no_surrounding_whitespace(text):
        raise ValueError("entry must not have leading or trailing whitespace")
    return True


def main():
    validate(ENTRY_LINE)
    output_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
