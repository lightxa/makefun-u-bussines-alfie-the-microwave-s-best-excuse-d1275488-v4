#!/usr/bin/env python3
"""The Microwave's Best Excuse - varian4, air traffic holding pattern.

Writes a single deadpan excuse, in the microwave's own voice, to
entry.txt inside the output directory. Pure stdlib, deterministic,
no network.
"""

import os

# The excuse, kept as one literal so the wording stays exactly as judged.
# Angle: the microwave is a plane stuck in a holding pattern. The heat
# is a landing it is still waiting for clearance to make, so it keeps
# circling your dinner like a flight that never touches down, while
# the soup stays exactly as cold as when it took off and the peas,
# who claimed the window seat, enjoy the view.
EXCUSE_TEXT = (
    "I'm circling your dinner in a holding pattern until the tower "
    "clears me to land the heat, so sit back with your seatbelt "
    "fastened and enjoy the view from thirty thousand feet while "
    "your soup stays exactly as cold as when it took off and the "
    "peas have the window seat"
)

# Gate from the competition kit: the entry must be a single line of
# 1 to 280 characters, not counting the trailing newline.
MIN_ENTRY_LENGTH = 1
MAX_ENTRY_LENGTH = 280
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def build_excuse() -> str:
    """Return the microwave's excuse exactly as it must be written."""
    return EXCUSE_TEXT


def validate_excuse(text: str) -> str:
    """Check the excuse against the kit's length gate and return it.

    Raises ValueError when the text is empty, over the limit, split
    across lines, or padded with stray whitespace, so a bad entry
    fails loudly here instead of being submitted silently.
    """
    if text != text.strip():
        raise ValueError("excuse must not have leading or trailing whitespace")
    if not MIN_ENTRY_LENGTH <= len(text) <= MAX_ENTRY_LENGTH:
        raise ValueError(
            "excuse must be %d-%d characters, got %d"
            % (MIN_ENTRY_LENGTH, MAX_ENTRY_LENGTH, len(text))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    return text


def resolve_output_dir() -> str:
    """Return the output directory from the environment, or the default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)


def write_entry(output_dir: str, text: str) -> str:
    """Write the excuse plus a trailing newline and return the path."""
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return output_path


def main() -> None:
    """Build, validate and write the entry."""
    excuse = validate_excuse(build_excuse())
    write_entry(resolve_output_dir(), excuse)


if __name__ == "__main__":
    main()
