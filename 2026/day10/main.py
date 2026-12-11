"""Advent of Code 2026 -- Day 10."""

from pathlib import Path
import sys
from itertools import count
import numpy as np
from queue import PriorityQueue
from heapq import heappop, heappush


def parsing(data):
    labs = []
    lab = []

    for line in data.splitlines():
        if len(line) > 0:
            lab.append([c for c in line])
        else :
            # print('blank line')
            labs.append(lab)
            lab = []
    else :
        labs.append(lab)
    
    start_pos = []
    end_pos = []
    
    for i, lab in enumerate(labs):
        for j, line in enumerate(lab):
            for k, c in enumerate(line):
                if c == '@':
                    start_pos.append((i,j,k))
                if c == 'S':
                    end_pos.append((i,j,k))

    return labs, start_pos, end_pos

def is_goal(vertex, labs):
    n = (len(vertex) - 1 )//2
    b = True
    for l in range(n):
        b = b and labs[vertex[0]][vertex[2*l+1]][vertex[2*(l+1)]] == 'S'
    return b

"""
Implementierung des Dijkstra Algorithmus
Kürzester Weg in einem gewichteten Graphen mit pos. Gewichten
"""


def dijkstra(get_nbs, start, labs):
    """ Dijkstra algorithm 
    Quelle: https://gist.github.com/qpwo/cda55deee291de31b50d408c1a7c8515
    """
    visited = set()
    cost = {start: 0}
    parents = {start: None}
    unexplored = PriorityQueue()

    unexplored.put((0, start))

    while unexplored:
        while not unexplored.empty():
            # get vertex with lowest cost
            _, vertex = unexplored.get()
            if vertex not in visited:
                break
        else :
            break

        if is_goal(vertex, labs):
            end = vertex
            break
        for nb, dist in get_nbs(vertex):
            # print(nb, dist, labs[nb[0]][nb[1]][nb[2]])
            if nb in visited:
                continue
            old_cost = cost.get(nb, float('inf'))
            new_cost = cost[vertex] + dist
            if new_cost < old_cost:
                unexplored.put((new_cost, nb))
                cost[nb] = new_cost
                parents[nb] = vertex
    return parents, cost, end
    # return cost

def astar(get_nbs, start, end, heuristic):
    """Suche den kürzesten Weg von start nach end mit A*.

    get_nbs(vertex) liefert Paare (Nachbar, Kantengewicht). Die Gewichte
    müssen nichtnegativ sein. heuristic(vertex, end) schätzt die Restkosten,
    darf sie nicht überschätzen und muss am Ziel 0 liefern.

    Wie bei dijkstra() ist das Ergebnis (parents, cost). Ist end nicht
    erreichbar, fehlt es in beiden Dictionaries. Für andere Knoten können
    die Kosten beim Abbruch noch vorläufig sein.
    """
    parents = {start: None}
    cost = {start: 0}
    order = count()
    unexplored = [(heuristic(start, end), 0, next(order), start)]

    while unexplored:
        _, neg_cost, _, vertex = heappop(unexplored)
        vertex_cost = -neg_cost
        if vertex_cost != cost[vertex]:
            continue
        if vertex == end:
            break

        for nb, dist in get_nbs(vertex):
            new_cost = vertex_cost + dist
            if new_cost < cost.get(nb, float('inf')):
                cost[nb] = new_cost
                parents[nb] = vertex
                priority = new_cost + heuristic(nb, end)
                # Bei gleichem f = g + h den größeren g-Wert bevorzugen.
                # Der Zähler verhindert, dass Knoten verglichen werden.
                heappush(unexplored, (priority, -new_cost, next(order), nb))

    return parents, cost

def part1(data):
    # Solve part 1 using the parsed input.
    labs, start_pos, _ = data
    
    def get_nbs(pos):
        out = []
        for d in [(-1,0), (1,0), (0,1), (0,-1)]:
            if labs[pos[0]][pos[1] + d[0]][pos[2]+d[1]] in '.S':
                out.append(((pos[0], pos[1]+d[0], pos[2]+d[1]), 1))
        return out
    
    costs = np.zeros((len(labs),len(start_pos)), dtype=np.int64)
    for k, start in enumerate(start_pos):
        _, cost, end = dijkstra(get_nbs, start, labs)
        costs[start[0], k] = cost[end]

    total = np.sum(costs, axis=1)

    return np.prod(total)


def part2(data):
    # Solve part 2 using the parsed input.
    labs, start_pos, end_pos = data
    start_pos2 = []
    end_pos2 = []
    for k, lab in enumerate(labs):
        tmp = [pos for pos in start_pos if pos[0]==k]
        pos = [k]
        for p in tmp:
            pos += p[1:]
        start_pos2.append(tuple(pos))
        
        tmp2 = [pos for pos in end_pos if pos[0]==k]
        pos2 = [k]
        for p in tmp2:
            pos2 += p[1:]
        end_pos2.append(tuple(pos2))
        # for line in lab:
        #     print(line)
    
    def get_nbs(pos):
        out = []
        for d in [(1,0), (0,1), (0,-1), (-1,0)]:
            n = (len(pos) - 1)//2
            possible = False
            values = []
            cand = [pos[0]]
            for l in range(n):
                v = labs[pos[0]][pos[2*l+1] + d[0]][pos[2*(l+1)]+d[1]] in '.@S'
                values.append(v)
                if v:
                    possible = True
                    cand += [pos[2*l+1] + d[0], pos[2*(l+1)]+d[1]]
                else :
                    cand += [pos[2*l+1], pos[2*(l+1)]]
            
            if possible:
                out.append((tuple(cand), 1))
        return out
    
    def estimate_remaining(vertex, goal):
        if vertex == goal:
            return 0
        else:
            n = (len(vertex) - 1) // 2
            d = 0
            for l in range(n):
                local_dist = abs(vertex[2*l+1] - goal[2*l+1])
                local_dist += abs(vertex[2*(l+1)] - goal[2*(l+1)])
                d = max(d, local_dist)

        return d
    
    costs = np.zeros(len(labs), dtype=np.int64)
    for k, (start, goal) in enumerate(zip(start_pos2, end_pos2)):
        # _, cost, end = dijkstra(get_nbs, start, labs)
        _, cost = astar(get_nbs, start, goal, estimate_remaining)
        costs[k] = cost[goal]
        # print(k, costs)

    print(costs)
    # total = np.sum(costs, axis=1)
    # print(total)

    return np.prod(costs)
    # return 0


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
