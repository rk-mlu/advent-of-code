"""Advent of Code 2026 -- Day 03."""

from pathlib import Path
import sys
import numpy as np


def parsing(data):
    lines = data.splitlines()

    m, n = len(lines), len(lines[0])

    F = np.zeros( (m,n), dtype=int)
    trees = []

    for i, line in enumerate(lines):
        trees.append([])
        for j, c in enumerate(line):
            if c == '#':
                F[i,j] = 1
                trees[i].append(j)
    print(n,m, np.sum(F))
    return F, trees

def part1(data):
    # Solve part 1 using the parsed input.
    F, trees = data
    count = 0

    for i,treeline in enumerate(trees):
        for k, j in enumerate(treeline[:-1]):
            # ul = (i, j)
            # print(treeline[k+1:])
            for pos in treeline[k+1:]:
                d = pos - j
                if i + d >= len(trees):
                    break
                if F[(i+d, j)]*F[(i+d, j+d)] == 1:
                    count += 1
    return count


def part2(data):
    # Solve part 2 using the parsed input.
    F, trees = data
    count = 0

    M = len(trees)
    
    for i,treeline in enumerate(trees):
        for j in treeline:
            for r in range(M-i):
                for d in range(M-j):
                    if r + d == 0 or i + d + r >= M or j - r < 0:
                        break
                    count += F[i+r, j+d]*F[i+d,j-r]*F[i+d+r,j-r+d]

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
