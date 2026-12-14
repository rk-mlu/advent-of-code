"""Advent of Code 2026 -- Day 12."""

from pathlib import Path
import sys
from heapq import heappop, heappush
from itertools import count


def parsing(data):
    rooms = dict()

    for line in data.splitlines():
        if len(line) == 0:
            continue
        elif 'Room' in line:
            label = line[6]
            rooms[label] = dict()
            rooms[label]['m'] = [[]]
            rooms[label]['r'] = []
        elif line[0] in '.#':
            rooms[label]['m'].append(['*']+[c for c in line]+['*'])
        elif len(line) > 0:
            rooms[label]['r'].append([c for c in line])

    for label in rooms.keys():
        n = len(rooms[label]['m'][1]) -2 
        rooms[label]['m'][0] = ['#']+n*['*']+['#'] 
        rooms[label]['m'].append(['#']+n*['*']+['#'])
    return rooms

def dijkstra_boundary(get_nbs, start, boundary):
    """Suche kürzeste Wege zu allen anderen erreichbaren Randknoten.

    get_nbs(vertex) liefert Paare (Nachbar, nichtnegatives Kantengewicht).
    Wie im Randgitter vorausgesetzt, sind Randknoten keine direkten Nachbarn.
    Andere Randknoten sind nur Ziele und werden nicht weiter durchlaufen.

    Gibt (parents, boundary_cost) zurück. boundary_cost enthält nur
    erreichbare Randziele; mit parents kann make_path() ihre Wege aufbauen.
    """
    goals = set(boundary)
    goals.discard(start)
    parents, cost = _dijkstra(get_nbs, start, goals)
    return parents, {goal: cost[goal] for goal in goals if goal in cost}


def _dijkstra(get_nbs, start, goals):
    remaining = set(goals)
    cost = {start: 0}
    parents = {start: None}
    order = count()
    unexplored = [(0, next(order), start)]

    while unexplored and remaining:
        vertex_cost, _, vertex = heappop(unexplored)
        if vertex_cost != cost[vertex]:
            continue
        if vertex in remaining:
            remaining.remove(vertex)
            continue

        for nb, dist in get_nbs(vertex):
            new_cost = vertex_cost + dist
            if new_cost < cost.get(nb, float('inf')):
                cost[nb] = new_cost
                parents[nb] = vertex
                heappush(unexplored, (new_cost, next(order), nb))

    return parents, cost

def build_graph(rooms):

    labels = list(rooms.keys())
    border = []

    nodes = dict()
    boundary = dict()

    modes = ['m' + j*'r' for j in range(10)]
    # print(modes)
    
    for mode in modes:
        nodes[mode] = dict()
        
        n = len(rooms[labels[0]][mode[-1]]) 
        relabel = {(0,n//2): 'NN', (n//2,0): 'WW', (n-1,n//2): 'SS', (n//2, n-1): 'EE'}
        d_list = {'WW': ( 0,-1, 'EE'), 'EE': (0, 1, 'WW'), 'SS': (1, 0, 'NN'),
                  'NN': (-1, 0, 'SS')}
        
        border = []
        if mode == 'm':
            for i in [0, n-1]:
                border += [(i,n//2), (n//2,i)]
        else :
            for j in range(n):
                border += [(j,  0, 'WW')]
                border += [(j,n-1, 'EE')]
                border += [(0,  j, 'NN')]
                border += [(n-1,j, 'SS')]
    
        boundary[mode] = set(border)

        for label in labels:
            room = rooms[label][mode[-1]]
            nodes[mode][label] = dict()

            if mode == 'm':
                def get_nbs(pos):
                    nbs = []
                    for d in [(0,1),(1,0),(0,-1),(-1,0)]:
                        cand = pos[0] + d[0], pos[1] + d[1]

                        if cand[0] < 0 or cand[0] >= n or cand[1] < 0 or cand[1] >= n:
                            continue

                        if room[pos[0]][pos[1]] == '*' and room[cand[0]][cand[1]] == '*':
                            continue
                        
                        if room[cand[0]][cand[1]] in '.':
                            nbs.append((cand, 1))
                        elif room[cand[0]][cand[1]] in '*':
                            nbs.append((cand, 0))
                    return nbs
            else :
                def get_nbs(pos):
                    nbs = []

                    cur_label = room[pos[0]][pos[1]]
                    cur_orientation = pos[2]

                    os = nodes[mode[:-1]][cur_label].get(cur_orientation, dict())

                    for orient in os:
                        nbs.append(((pos[0], pos[1], orient),
                                    nodes[mode[:-1]][cur_label][cur_orientation][orient]))
                    
                    d = d_list[cur_orientation]

                    cand = pos[0] + d[0], pos[1] + d[1], d[2]

                    if cand[0] >= 0 and cand[0] < n and cand[1] >= 0 and cand[1] < n:
                        nbs.append((cand,0))

                    return nbs

            
            coarse_graph = {}

            for start in boundary[mode]:
                _, distances = dijkstra_boundary(get_nbs, start, boundary[mode])
                coarse_graph[start] = distances

            rooms[label]['M'] = coarse_graph
            
            for node in coarse_graph.keys():
                if mode == 'm':
                    nodes[mode][label][relabel[node]] = {relabel[n]: item for n, item in coarse_graph[node].items()}
                else :
                    #     print(node)
                    ds = {n[-1]: item for n, item in coarse_graph[node].items()}
                    if len(ds) > 0:
                        nodes[mode][label][node[-1]] = ds
                    # nodes[mode][label][relabel[node[:-1]]] = {relabel[n[:-1]]: item for n, item in coarse_graph[node].items()}
        
    return rooms, nodes


def part1(data):
    # Solve part 1 using the parsed input.
    rooms = data
    rooms, nodes = build_graph(rooms)
    # print(nodes)

    # for label in rooms.keys():
    #     for mode in nodes.keys():
    #         print(mode, label)
    #         for label2, vals in nodes[mode][label].items():
    #             if len(vals) > 0:
    #                 print(label2, vals)

    return nodes['mrrrrrrrrr']['T']['WW']['EE']-1


def main():
    script = Path(__file__).resolve()
    if script.parent.name != "aux":
        sys.path.insert(0, str(script.parents[2] / "aux"))
    from aoc import read_input

    data = parsing(read_input(script, description=__doc__))
    print(f"Answer to part 1: {part1(data)}")


if __name__ == "__main__":
    main()
