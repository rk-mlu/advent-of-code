"""Template for an Advent of Code solution."""

from pathlib import Path
import sys


def parsing(data):
    return data.splitlines()


def part1(data):
    # Solve part 1 using the parsed input.
    return 0


def part2(data):
    # Solve part 2 using the parsed input.
    return 0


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
