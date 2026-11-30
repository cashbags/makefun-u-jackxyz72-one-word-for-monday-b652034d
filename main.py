"""One Word Monday — entry program.

Writes exactly one fixed word to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
The word is a constant in this file; the program only copies it out.
"""

import os

WORD = "Eos"

# The gate allows 1-20 characters of UTF-8 text, not only white space,
# and the entry must be exactly one word: refuse to write anything
# outside it rather than hand the judge an invalid entry. The word
# itself is chosen in DESIGN.md against the naming brief — a name,
# not a description, a mood, or a joke.
assert 1 <= len(WORD) <= 20, "entry word outside the 1-20 character gate"
assert WORD == WORD.strip(), "entry word has surrounding white space"
assert " " not in WORD and "\n" not in WORD and "\t" not in WORD, (
    "entry must be exactly one word"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
