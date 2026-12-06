"""Last Slice, One Line -- variant 2 (make.fun).

Writes a single one-liner, spoken in the voice of the last slice of
pizza left in the box that nobody took, to /output/entry.txt.

Angle: the slice writes its last will and testament before the box
is thrown away -- a formal farewell with concrete bequests (crust
to the dog, cheese to the bin) and a punchline aimed at whoever
shut the lid. Genuinely different from variant 1's "save the best
for last, still in the fridge" angle: different scene, different
voice, different joke.

Pure standard library, deterministic, no network at runtime.
"""

ENTRY = (
    "I hereby bequeath my crust to the dog, my cheese to the bin, "
    "and my dignity to the coward who shut this lid."
)

MAX_CHARS = 140


def main():
    """Validate the entry against the kit gate and write it out."""
    validate_entry(ENTRY)
    write_entry(ENTRY)


def validate_entry(text):
    """Enforce the kit gate: UTF-8 text, 1 to 140 chars, one line."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def write_entry(text):
    """Write the entry exactly, with no trailing newline, to the output."""
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("wrote /output/entry.txt (%d characters)" % len(text))


if __name__ == "__main__":
    main()
