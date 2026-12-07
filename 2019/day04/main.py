"""Advent of Code 2019 -- Day 04."""

from pathlib import Path
import sys
from itertools import pairwise


def parsing(data):
    parts = data.split('-')
    low = int(parts[0])
    high = int(parts[1])
    return low, high

def is_valid(j):
    digits = []
    for k in range(6):
        q, j = divmod(j, 10**(5 - k))
        digits.append(q)

    ans = False
    for n,m in pairwise(digits):
        # print(n,m)
        if m < n:
            ans = False
            break
        elif m == n:
            ans = True

    # print(digits)

    return ans

def is_valid2(j):
    ans = is_valid(j)

    if ans:
        js = str(j)
        for k in range(1,10):
            k2 = str(k*11)
            k3 = str(k*111)
            if k2 in js and k3 not in js:
                return True

    return False

def part1(data):
    # Solve part 1 using the parsed input.
    count = 0
    low, high = data
    for j in range(low, high+1):
        if is_valid(j):
            count += 1

    return count


def part2(data):
    # Solve part 2 using the parsed input.
    count = 0
    low, high = data
    for j in range(low, high+1):
        if is_valid2(j):
            count += 1

    return count


def main():
    script = Path(__file__).resolve()
    if script.parent.name != "aux":
        sys.path.insert(0, str(script.parents[2] / "aux"))
    from aoc import read_input

    data = parsing(read_input(script, description=__doc__))
    print(f"Answer to part 1: {part1(data)}")
    print(f"Answer to part 2: {part2(data)}")


if __name__ == "__main__":
    main()
