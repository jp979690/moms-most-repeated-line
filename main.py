#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — entry program.

Writes one line to /output/entry.txt: the sentence your mom has
repeated ten thousand times, word for word the way she says it.

The line: the two great maternal classics in a single breath — money
does not grow on trees, and turn off the light, you are not paying
the electric bill. Specific enough that the whole family hears her
voice in it.

Deterministic: no input, no network, same bytes on every run.
"""

import os

LINE = (
    "Money doesn't grow on trees \u2014 and turn off that light, "
    "you're not paying the electric bill!"
)


# The sealed scorer accepts 1 to 200 characters; guard the line at runtime.
assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
