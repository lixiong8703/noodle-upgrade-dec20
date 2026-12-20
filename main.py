"""Write the one-sentence instant noodle upgrade entry to /output/entry.txt."""

import os

ENTRY = (
    "Fry chopped kimchi until its edges caramelize and its chili juices turn "
    "glossy, then toss it through the steaming noodles for tangy, fiery crunch "
    "in every slippery, savory bite."
)


def validate(text):
    """Reject anything that is not one English sentence of 1-180 characters."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-empty text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 180:
        raise ValueError("entry must be at most 180 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    text.encode("utf-8")
    return text


def main():
    text = validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
    print(path)
    print(len(text))


if __name__ == "__main__":
    main()
