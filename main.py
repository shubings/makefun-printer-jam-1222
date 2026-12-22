"""The printer explains why it jammed again, in its own voice.

Construction: a specific page number, a blinking-protest motive, the
universally recognised final_FINAL_v9 filename, and a deadline three
minutes away give the machine a petty, concrete grudge instead of a
generic tired-printer joke.
"""

import os

LIMIT = 160

ENTRY = (
    "Page 47 wasn't a jam; it was my orange-light protest against "
    "printing your 'final_FINAL_v9' at 8:57 for a 9:00 meeting."
)


def entry_path():
    """Choose $MAKEFUN_OUTPUT_DIR, else /output, else the cwd."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return os.path.join(override, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./entry.txt"


def main():
    assert 1 <= len(ENTRY) + 1 <= LIMIT, f"{len(ENTRY) + 1} chars, limit {LIMIT}"
    assert "\n" not in ENTRY
    path = entry_path()
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
