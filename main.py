#!/usr/bin/env python3
"""Write one line of plain text to /output/entry.txt.

One line of Python that flattens a nested list of arbitrary depth and prints the flat list: a self-referential lambda bound by the walrus operator, so the comprehension calls itself on every nested list and wraps every plain value. No stdlib one-call flatten exists for arbitrary nesting, so the line does a real job a reader can paste into real code.

97 characters, inside the competition gate of 1-500 characters, plain
UTF-8 text, single line, no trailing newline. Python 3, standard library
only, no network.
"""

import os

LINE = """print((f:=lambda x:[y for z in x for y in(f(z)if isinstance(z,list)else[z])])([1,[2,[3,4],5],6]))"""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(LINE) <= 500, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
