"""Template for an Advent of Code solution."""

import argparse
from pathlib import Path
import re
import sys


def parsing(data):
    return data.splitlines()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        help="Read a local file instead of input1.txt. Relative paths start in the day directory.",
    )
    args = parser.parse_args()

    day_dir = Path(__file__).resolve().parent
    year, day_name = day_dir.parent.name, day_dir.name
    if not re.fullmatch(r"[0-9]{4}/day(?:0[1-9]|1[0-9]|2[0-5])", f"{year}/{day_name}"):
        parser.error("Copy the template into a YYYY/dayDD/ directory first.")

    sys.path.insert(0, str(day_dir.parents[1] / "aux"))
    import aoc

    if args.input is None:
        data = aoc.dl_data(int(day_name[3:]), int(year), day_dir / "input1.txt")
    else:
        input_path = day_dir / args.input
        if not input_path.is_file():
            parser.error(f"Input file not found: {input_path}")
        data = aoc.get_input(input_path)

    lines = parsing(data)

    # Part I
    ans1 = 0
    print(f'Answer to part 1: {ans1}')

    # Part II
    ans2 = 0
    print(f'Answer to part 2: {ans2}')


if __name__ == "__main__":
    main()
