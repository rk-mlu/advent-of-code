"""Advent of Code 2026 -- Day 08."""

from pathlib import Path
import sys
from math import sqrt, floor


def parsing(data):
    lines = data.splitlines()

    seed = lines[0].split(' ')[-1]
    start = int(lines[1].split(': ')[-1])
    length = int(lines[2].split(': ')[-1])

    return seed, start, length


def part1(data):
    # Solve part 1 using the parsed input.
    seed, start, length = data

    password = seed
    
    N = 1
    while len(password) < start + length:
        phrase = password[N-1:2*N-1]
        password += phrase[::-1]
        # print(phrase)
        N += 1
    
    return password[start-1:start-1+length]


def part2(data):
    # Solve part 2 using the parsed input.
    print(data)
    seed, start, length = data
    password = seed
    len_seed = len(seed)

    new_start = 100000000000000 + start - 1
    new_length = new_start + length

    N_max = floor(sqrt(2*(new_length - len(seed)))+1)
    print(len_seed + N_max*(N_max + 1)//2 - new_length)

    N = 1
    while len(password) < 2*N_max:
        phrase = password[N-1:2*N-1]
        password += phrase[::-1]
        N += 1
    
    print(len(password) - 2*N_max)
    phrase = password[N_max-1:2*N_max-1]
    phrase = phrase[::-1]
    local_start = new_start - len_seed - (N_max - 1)*N_max//2 
    print(phrase[local_start-3:local_start+length+3])

    
    return phrase[local_start:local_start+length]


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
