"""Name a Tiny Holiday for Today.

Pure stdlib Python. Writes one tiny invented holiday (a name plus a
one-line way to celebrate it, at most 140 characters) to
/output/entry.txt, deterministically.
"""

import os

ENTRY = (
    "National Second-Sip Day: remake your favourite drink, sit somewhere "
    "sunny, and toast the first ordinary thing that went right today."
)


def main():
    # Gate: UTF-8 text, 1-140 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
