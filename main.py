"""One-line grilled cheese recipe entry.

Bread, a three-cheese blend, mayo for the crust, low-and-slow timing,
and a fried cheese skirt folded back in as the trick -- all inside one
sentence a cook can follow exactly as written.
"""

import os

LINE = (
    "2 thick sourdough slices, grated sharp cheddar+Gruyere+mozzarella, "
    "thin mayo edge-to-edge outside, low heat 3-4 min/side under lid till deep gold; "
    "trick: fry cheese skirt on pan, fold it back in."
)


def main():
    # The grader reads /output/entry.txt; locally that path may not be
    # writable, so fall back to ./entry.txt in the working directory.
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        target = "./entry.txt"
    try:
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
