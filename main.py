"""Write the entry text for the cat-name one-liner competition.

The entry is a single line of plain text: the cat's name and the real
reason behind it. The grader runs this file and reads /output/entry.txt,
which must be UTF-8 text of 1 to 280 characters, not only white space.
"""

import os

ENTRY = (
    "Biscuit, because every night at nine he climbs on my chest "
    "and kneads like he's paid by the biscuit."
)


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit("entry must be 1-280 characters, got %d" % len(text))
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read it back: the graded file must be byte-identical to the text
    # this program decided on, with no trailing newline added by the writer.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("entry.txt differs from the entry text")
    print("wrote %d chars to %s" % (len(text), path))


if __name__ == "__main__":
    main()
