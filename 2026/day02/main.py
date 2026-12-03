"""Advent of Code 2026 -- Day 02."""

from pathlib import Path
import sys

from collections import Counter

def parsing(data):
    prog = []
    for c in data:
        if c == 'r':
            prog.append(0)
        if c == 'o':
            prog.append(1)
        if c == 'y':
            prog.append(2)
        if c == 'g':
            prog.append(3)
        if c == 'b':
            prog.append(4)
        if c == 'v':
            prog.append(5)

    return prog


def part1(data):
    # Solve part 1 using the parsed input.
    pos = 0
    dist = 0
    
    for wp in data:
        if wp <= pos:
            dist += 6 + wp - pos
        else :
            dist += wp - pos
            
        pos = wp

    return dist


def part2(data):
    # Solve part 2 using the parsed input.
    cnt = Counter(data)
    print(cnt)
    
    total = 6*len(data)
    for i in range(1,6):
        if cnt[i] > 0:
            return total - 6 + i

    return total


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
