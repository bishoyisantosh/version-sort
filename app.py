"""Numeric release numbers without suffixes.

Run python app.py --demo or python app.py < input.txt
Example input:
2.10 2.9 1.3
"""
import sys
import re

EXAMPLE = "2.10 2.9 1.3"


def require(condition):
    if not condition:
        raise ValueError("Check input range or format")


def report(raw):
    require(raw.strip())
    words = raw.split()
    def components(tag):
        require(re.fullmatch(r"[0-9]+(?:\.[0-9]+)*", tag))
        parts = list(map(int, tag.split(".")))
        while parts and parts[-1] == 0:
            parts.pop()
        return parts
    print(*sorted(words, key=components), sep="\n")


if __name__ == "__main__":
    if sys.argv[1:] == ["--help"]:
        print(__doc__)
    else:
        try:
            report(EXAMPLE if sys.argv[1:] == ["--demo"] else sys.stdin.read())
        except (ValueError, ArithmeticError, IndexError, RecursionError):
            sys.exit("Invalid input. Run python app.py --help for an example.")
