"""The Microwave's Best Excuse: write the one-line excuse to entry.txt."""

import os

ENTRY_TEXT = (
    "I'm circling your dinner in a holding pattern until the tower clears "
    "me to land the heat, so sit back with your seatbelt fastened and enjoy "
    "the view from thirty thousand feet while your soup stays exactly as cold "
    "as when it took off and the peas have the window seat"
)


def output_path():
    """Return the path of entry.txt inside the configured output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(output_dir, "entry.txt")


def check_entry(text):
    """Enforce the kit gate: 1 to 280 characters, single line, non-blank."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 280:
        raise ValueError("entry must be at most 280 characters")
    return text


def main():
    text = check_entry(ENTRY_TEXT)
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
