"""Template for an Advent of Code solution."""

import argparse
from pathlib import Path
import re
import sys

from collections import defaultdict


def parsing(data):
    lines = data.splitlines()
    
    out = []
    for line in lines:
        out.append(line.split(','))
    
    return out

def move(commands):
    
    positions = set()
    dirs = {'R': (1,0), 'U': (0,1), 'D':(0,-1), 'L': (-1,0)}
    
    pos = (0,0)
    timing = defaultdict(list)
    time = 0

    for com in commands:
        d = dirs[com[0]]
        steps = int(com[1:])

        for j in range(steps):
            time += 1
            pos = (pos[0] + d[0], pos[1] + d[1])
            timing[pos].append(time)
            positions.add(pos)

    return positions, timing

def part1(data):
    # Solve part 1 using the parsed input.

    coms1, coms2 = data[0], data[1]
    
    positions1,_ = move(coms1)
    positions2,_ = move(coms2)
    
    intersections = positions1 & positions2

    dist = 2**64 - 1
    for pt in intersections:
        dist = min(dist, abs(pt[0]) + abs(pt[1]))

    return dist


def part2(data):
    # Solve part 2 using the parsed input.

    coms1, coms2 = data[0], data[1]
    
    positions1, timings1 = move(coms1)
    positions2, timings2 = move(coms2)
    
    intersections = positions1 & positions2

    sum_time = 2**64 - 1

    for pt in intersections:
        sum_time = min(sum_time, timings1[pt][0] + timings2[pt][0])  

    return sum_time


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
