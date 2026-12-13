"""Advent of Code 2026 -- Day 11."""

from pathlib import Path
import sys


def parsing(data):
    instr = []
    for line in data.splitlines():
        parts = line.split(' ')
        instr.append(parts)
    return instr


def part1(data):
    # Solve part 1 using the parsed input.
    acc = 2026

    for line in data:
        if line[3] == '+':
            add = True
        else :
            add = False
        if line[2] == 'acc':
            pos = 2
            X = int(line[4])
        else :
            pos = 4
            X = int(line[2])
        
        cond = True

        if len(line) == 9:
            Z = int(line[-1])
            if line[-2] == '<':
                cond = acc < Z
            else :
                cond = acc > Z


        if cond:
            if add:
                acc += X
            else :
                if pos == 2:
                    acc = acc - X
                else :
                    acc = X - acc

    return acc

def compress_set(intervals):
    out = []

    intervals.sort()

    N = len(intervals)
    n = 0

    while n < N:
        left, right = intervals[n]
        m = 1
        
        while n + m < N:
            mleft, mright = intervals[n+m] 

            if right >= mleft:
                right = max(right, mright)
                m += 1
            else :
                break

        out.append((left, right))
        n += m

    return out

def count_ints(intervals):
    intervals = compress_set(intervals)
    count = 0

    for left, right in intervals:
        count += right - left

    return count


def part2(data):
    # Solve part 2 using the parsed input.
    intervals = []
    intervals.append((2026, 2027))
    print(intervals)

    for line in data[::-1]:
        new_intervals = []
        if line[3] == '+':
            add = True
        else :
            add = False
        if line[2] == 'acc':
            pos = 2
            X = int(line[4])
        else :
            pos = 4
            X = int(line[2])
        
        if len(line) == 9:
            intervals_tmp = []
            Z = int(line[-1])
            for left, right in intervals:
                if add:
                    left_new = left - X
                    right_new = right - X
                    Z_new = Z + X
                else :
                    if pos == 2:
                        left_new = left + X 
                        right_new = right + X
                        Z_new = Z - X
                    else :
                        left_new = X - right + 1
                        right_new = X - left + 1
                        Z_new = X - Z
                
                if line[-2] == '<':
                    if Z > left_new and Z < right_new:
                        intervals_tmp.append((left, Z_new))
                        intervals_tmp.append((Z_new, right))
                    else :
                        intervals_tmp.append((left, right))
                elif line[-2] == '>':
                    if Z < right_new-1 and Z >= left_new:
                        intervals_tmp.append((left, Z_new + 1))
                        intervals_tmp.append((Z_new + 1, right))
                    else:
                        intervals_tmp.append((left, right))

            intervals = intervals_tmp
        
        for left, right in intervals:
            if add:
                left_new = left - X
                right_new = right - X
            else :
                if pos == 2:
                    left_new = left + X 
                    right_new = right + X 
                else :
                    left_new = X - right + 1
                    right_new = X - left + 1

            if len(line) != 9:
                new_intervals.append((left_new, right_new))
            else:
                Z = int(line[-1])
                if line[-2] == '<':
                    executed = (left_new, min(right_new, Z))
                    skipped = (max(left, Z), right)
                else:  # acc > Z
                    executed = (max(left_new, Z + 1), right_new)
                    skipped = (left, min(right, Z + 1))

                for lo, hi in (executed, skipped):
                    if lo < hi:
                        new_intervals.append((lo, hi))
                        
        intervals = compress_set(new_intervals)
        
        print(line)
        print(intervals)

    return count_ints(intervals)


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
