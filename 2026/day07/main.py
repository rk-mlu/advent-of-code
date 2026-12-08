"""Advent of Code 2026 -- Day 07."""

from pathlib import Path
import sys
import sympy as sp

def parsing(data):
    syms = dict()
    equations = []

    for line in data.splitlines():
        parts = line.split(' ')
        if parts[0] not in syms.keys():
            syms[parts[0]] = sp.symbols(parts[0])
        if 'at' in line:
            pos = parts[-1].split(',')
            pos = int(pos[0]) + 1j*int(pos[1])
            equations.append( syms[parts[0]] - pos)
        if 'from' in line:
            pos = parts[2].split(',')
            if parts[-1] not in syms.keys():
                syms[parts[-1]] = sp.symbols(parts[-1])

            equations.append(syms[parts[0]] - syms[parts[-1]] - int(pos[0]) -
                                  1j*int(pos[1]))
        if 'between' in line:
            if parts[3] not in syms.keys():
                syms[parts[3]] = sp.symbols(parts[3])
            if parts[5] not in syms.keys():
                syms[parts[5]] = sp.symbols(parts[5])
            equations.append(2*syms[parts[0]] - syms[parts[3]] - syms[parts[5]])

    return equations, syms


def part1(data):
    # Solve part 1 using the parsed input.
    equations, syms = data

    res = sp.solve(equations, list(syms.values()))

    pos = res[syms['SHOVEL']]

    return pos

def part2(data):
    # Solve part 2 using the parsed input.
    equations, syms = data

    res = sp.solve(equations, list(syms.values()))
    pos = res[syms['X']]

    return pos

def main():
    script = Path(__file__).resolve()
    if script.parent.name != "aux":
        sys.path.insert(0, str(script.parents[2] / "aux"))
    from aoc import read_input

    data = parsing(read_input(script, description=__doc__))
    equations, syms = data

    res = sp.solve(equations, list(syms.values()))

    print(f"Answer to part 1: {int(sp.re(res[syms['SHOVEL']]))},{int(sp.im(res[syms['SHOVEL']]))}")
    print(f"Answer to part 2: {int(sp.re(res[syms['X']]))},{int(sp.im(res[syms['X']]))}")


if __name__ == "__main__":
    main()
