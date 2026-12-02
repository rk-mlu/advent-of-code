"""Template for an Advent of Code solution."""

import argparse
from pathlib import Path
import re
import sys

from collections import Counter


def parsing(data):
    nums = []
    for line in data.splitlines():
        nums.append(int(line))

    # print(nums)
    return nums



def part1(data):
    # Solve part 1 using the parsed input.
    cnt = Counter(data)
    # print(cnt.most_common(3))
    res = 1
    for it, f in cnt.most_common(3):
        res *= it

    return res


def part2(data):
    # Solve part 2 using the parsed input.
    cnt = Counter(data)
    print(cnt.most_common())
    res = 1
    for it, f in cnt.most_common()[-3:]:
        print(it)
        res *= it

    return res
    return 0


def read_input():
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
        return aoc.dl_data(int(day_name[3:]), int(year), day_dir / "input1.txt")

    input_path = day_dir / args.input
    if not input_path.is_file():
        parser.error(f"Input file not found: {input_path}")
    return aoc.get_input(input_path)


def main():
    data = parsing(read_input())
    print(f"Answer to part 1: {part1(data)}")
    print(f"Answer to part 2: {part2(data)}")


if __name__ == "__main__":
    main()
