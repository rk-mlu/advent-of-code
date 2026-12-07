"""Advent of Code 2026 -- Day 06."""

from pathlib import Path
from collections import defaultdict
import sys

from math import sqrt, floor
import numpy as np

def parsing(data):
    nbs = defaultdict(set)
    for line in data.splitlines():
        id1, id_list = line.split('-')
        i = int(id1)

        for idn in id_list.split(','):
            n = int(idn)
            nbs[i].add(n)     
            nbs[n].add(i)
        # print(line, i, nbs[i])

    return nbs


def part1(data):
    # Solve part 1 using the parsed input.

    steps = floor(sqrt(len(data.keys())))
    # print(steps)
    
    corners = []
    for key in data.keys():
        if len(data[key]) == 2:
            corners.append(key)

    # print(corners)

    discovered = []
    for k, start in enumerate(corners):
        todo = set()
        todo.add(start)
        discovered.append(set())

        for j in range(steps):
            new_todo = set()
            while len(todo) > 0:
                i = todo.pop()
                discovered[k].add(i)

                for nb in data[i]:
                    if nb not in discovered[k]:
                        new_todo.add(nb)
            todo = new_todo

    
    for k in range(3):
        discovered[-1] &= discovered[k]
    
    ans = discovered[-1].pop()

    return ans


def part2(data):
    # Solve part 2 using the parsed input.
    steps = floor(sqrt(len(data.keys())))
    corners = []
    for key in data.keys():
        if len(data[key]) == 2:
            corners.append(key)

    print(corners)

    M = np.zeros((steps, steps), dtype=np.int64)

    M[0,0] = corners[0]
    discovered = set()
    discovered.add(M[0,0])
    for j, i in enumerate(data[M[0,0]]):
        M[j, 1-j] = i 
        discovered.add(M[1-j,j])

    for k in range(2,2*steps-1):

        for j in range(k-1):
            if j < steps-1 and k - j - 1 < steps:
                cands = data[M[k-j-1,j]].intersection(data[M[k-j-2, j+1]])

                for cand in cands:
                    if cand not in discovered:
                        M[k-j-1,j+1] = cand
                        discovered.add(cand)
        
        if k < steps:
            cands = data[M[k-1,0]]
            for cand in cands:
                if cand not in discovered:
                    M[k,0] = cand
                    discovered.add(cand)
            
            cands = data[M[0,k-1]]
            for cand in cands:
                if cand not in discovered:
                    M[0,k] = cand
                    discovered.add(cand)

    ref_pts = [np.array([47, 30]), np.array([29, 59]), np.array([56, 35])]
    print(ref_pts[1] - ref_pts[0], ref_pts[2] - ref_pts[0])

    act_pts = []

    for j in range(3):
        x = np.argwhere(M==j+1)
        act_pts.append(np.array((int(x[0][0]), int(x[0][1]))))
    
    x = np.argwhere(M==2026)
    act_pts.append(np.array((int(x[0][0]), int(x[0][1]))))

    print(act_pts[1] - act_pts[0], act_pts[2] - act_pts[0], act_pts[3]-act_pts[0])
 
    t = act_pts[3] - act_pts[0] + ref_pts[0]

    return t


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
