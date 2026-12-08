#!/usr/bin/env python3
"""Write one sentence that would make a complete stranger smile.

The line: a grandma, a smart speaker, and a whispered name — warmth with
two turns the reader cannot see coming from the prompt alone.
"""

import os

ENTRY = (
    "I told my grandma the smart speaker couldn't hear her, so she leaned in "
    "and whispered 'I know you're in there, Janet' \u2014 and now I'm pretty "
    "sure it's been avoiding us."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert "http" not in text and "0x" not in text, "no links or wallet addresses"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
