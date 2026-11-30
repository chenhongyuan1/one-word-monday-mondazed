"""One Word Monday entry for make.fun.

The program writes exactly one word summing up Monday
to /output/entry.txt, as the bounty requires.
The word is 1 to 16 characters, UTF-8, and nothing else.
"""

import os

WORD = "Mondazed"


def main():
    text = WORD.strip()
    assert 1 <= len(text) <= 16
    for target in ("/output/entry.txt", "output/entry.txt"):
        directory = os.path.dirname(target)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
