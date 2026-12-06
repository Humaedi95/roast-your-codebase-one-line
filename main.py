"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutally honest roast line about a messy codebase
to /output/entry.txt. One sentence, one line, well under the
180-character cap -- no filler, no second sentence, no trailing newline
so the file holds exactly the roast and nothing else.
"""

import os

ROAST = (
    "Four auth systems, zero owners, and a README that still says "
    "'coming soon' \u2014 your repo doesn't need a rewrite, "
    "it needs a restraining order."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ROAST.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"roast is {len(text)} chars, must be 1-180")
    if "\n" in text:
        raise ValueError("roast must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
