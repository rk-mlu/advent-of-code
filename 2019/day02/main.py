"""AOC 2019, Day 02"""

import argparse
from pathlib import Path
import re
import sys


def parsing(data):
    nums = [int(n) for n in data.split(',')]

    return nums

def part1(nums):
    pos = 0

    while pos < len(nums):
        if nums[pos] == 99:
            break
        else:
            pos1 = nums[pos+1]
            pos2 = nums[pos+2]
            pos3 = nums[pos+3]

            if nums[pos] == 1:
                nums[pos3] = nums[pos1] + nums[pos2]
            elif nums[pos] == 2:
                nums[pos3] = nums[pos1] * nums[pos2]
        pos += 4
    return nums[0]

def part2(data):

    for i in range(100):
        for j in range(100):
            nums = parsing(data)
            nums[1] = i
            nums[2] = j
            
            res = part1(nums)
            if res == 19690720:
                return 100*i + j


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

    nums = parsing(data)
    print(nums)

    

    # Part I
    nums[1] = 12
    nums[2] = 2
    ans1 = part1(nums)
    print(f'Answer to part 1: {ans1}')

    # Part II
    ans2 = part2(data)
    print(f'Answer to part 2: {ans2}')


if __name__ == "__main__":
    main()
