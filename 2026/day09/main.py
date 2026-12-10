"""Advent of Code 2026 -- Day 09."""

from pathlib import Path
import sys


def parsing(data):
    data = data.splitlines()
    # N = len(data)
    M = len(data[0])
    # print(N, M)

    out = []
    out.append((M+2)*['#'])
    for line in data:
        out.append(['#'] + [c for c in line] + ['#'])
    out.append((M+2)*['#'])
    return out


def time2print(board):
    time = 0
    base = dict()
    base['|'] = 2
    base['-'] = 3
    base['F'] = 5
    base['7'] = 7
    base['L'] = 11
    base['J'] = 13
    base['.'] = 0
    base['#'] = 0

    for i in range(len(board)):
        for j in range(len(board[0])):
            time += base[board[i][j]] * (1 + (i-1) + 1000*(j-1))
    
    return time

def get_trace(i,j,is_blocked):
    traces = set(['|', '-', 'F', '7', 'L', 'J'])
    nbs = set([(i-1,j), (i+1,j), (i, j-1), (i, j+1)])

    if (i-1,j) in is_blocked:
        traces.discard('|')
        traces.discard('L')
        traces.discard('J')
        nbs.remove((i-1,j))
    if (i+1,j) in is_blocked:
        traces.discard('|')
        traces.discard('F')
        traces.discard('7')
        nbs.remove((i+1,j))
    if (i,j-1) in is_blocked:
        traces.discard('-')
        traces.discard('7')
        traces.discard('J')
        nbs.remove((i,j-1))
    if (i,j+1) in is_blocked:
        traces.discard('-')
        traces.discard('F')
        traces.discard('L')
        nbs.remove((i,j+1))

    return traces.pop(), nbs
    

def deduce_board(data):
    
    todo = set()

    for i in range(len(data)):
        for j in range(len(data[0])):
            if data[i][j] == '.':
                todo.add((i,j))
    
    active = todo.copy()
    while len(active) > 0:
        changed = set()
        
        for i,j in active:
            if data[i][j] != '.':
                continue
            nbs = None

            if data[i-1][j] in '|F7':
                if data[i+1][j] in '|JL':
                    data[i][j] = '|'
                    todo.remove((i,j))
                    nbs = set([(i,j+1), (i,j-1)])
                if data[i][j+1] in '-J7':
                    data[i][j] = 'L'
                    todo.remove((i,j))
                    nbs = set([(i+1,j), (i,j-1)])
                if data[i][j-1] in '-LF':
                    data[i][j] = 'J'
                    todo.remove((i,j))
                    nbs = set([(i+1,j), (i,j+1)])
            elif data[i+1][j] in '|JL':
                if data[i][j+1] in '-J7':
                    data[i][j] = 'F'
                    todo.remove((i,j))
                    nbs = set([(i-1,j), (i,j-1)])
                if data[i][j-1] in '-LF':
                    data[i][j] = '7'
                    todo.remove((i,j))
                    nbs = set([(i-1,j), (i,j+1)])
            elif data[i][j+1] in '-J7':
                if data[i][j-1] in '-LF':
                    data[i][j] = '-'
                    todo.remove((i,j))
                    nbs = set([(i-1,j), (i+1,j)])
            
            if not nbs:
                is_blocked = set()
            
                if data[i-1][j] in '#LJ-':
                    is_blocked.add((i-1,j))
                if data[i+1][j] in '#F7-':
                    is_blocked.add((i+1,j))
                if data[i][j-1] in '#|J7':
                    is_blocked.add((i,j-1))
                if data[i][j+1] in '#|FL':
                    is_blocked.add((i,j+1))

                if len(is_blocked) == 2:
                    data[i][j], nbs = get_trace(i, j, is_blocked)
                    todo.remove((i,j))

            if nbs:
                new_nbs = todo.intersection(nbs)
                changed.update(new_nbs)
        active = changed
    return data

def part1(data):
    # Solve part 1 using the parsed input.
    board = deduce_board(data)
    return time2print(board)

def go2end(i,j,d,board):
    t = board[i][j]
    ct = 0
    while 't' != '.' and ct < 15000:
        ct += 1
        if t == '-':
            if d == 1:
                j += 1
            elif d == -1: 
                j -= 1
        if t == '|':
            if d == 1j:
                i -= 1
            elif d == -1j: 
                i += 1
        if t == '7':
            if d == 1j:
                d = -1
                j -= 1
            elif d == 1: 
                i += 1
                d = -1j
        if t == 'J':
            if d == 1: 
                i -= 1
                d = 1j
            elif d == -1j:
                j -= 1
                d = -1
        if t == 'L':
            if d == -1j:
                j += 1
                d = 1
            elif d == -1: 
                i -= 1
                d = 1j
        if t == 'F':
            if d == 1j:
                j += 1
                d = 1
            elif d == -1: 
                i += 1
                d = -1j

        t = board[i][j]
        # print(i, j, t)

    return i, j

def get_trace2(old_d, new_d):
    if old_d + new_d == 2*1j or old_d + new_d == -2*1j:
        return '|'
    if old_d + new_d == 2 or old_d + new_d == -2:
        return '-'
    if old_d == 1j:
        if new_d == 1:
            return 'F'
        if new_d == -1:
            return '7'
    elif old_d == 1:
        if new_d == -1j:
            return '7'
        if new_d == 1j:
            return 'J'
    elif old_d == -1j:
        if new_d == 1:
            return 'L'
        if new_d == -1:
            return 'J'
    elif old_d == -1:
        if new_d == 1j:
            return 'L'
        if new_d == -1j:
            return 'F'

def findblocks(board):
    todo = set()

    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i][j] == '.':
                todo.add((i,j))

    print(len(todo)) 

    for i,j in todo:

        nbs = todo.intersection(set([(i+1,j), (i-1,j), (i,j+1), (i,j-1)]))

        end = (i,j)

        if board[i+1][j] in '|LJ':
            d = -1j
            end = go2end(i+1, j, d, board)
        if board[i-1][j] in '|F7':
            d = 1j
            end = go2end(i-1, j, d, board)
        if board[i][j-1] in '-LF':
            d = -1
            end = go2end(i, j-1, d, board)
        if board[i][j+1] in '-J7':
            d = 1
            end = go2end(i, j+1, d, board)

        if end in nbs:
            nbs.remove(end)
            if len(nbs) == 1:
                k, l = nbs.pop()
                new_d = (i-k)*1j + (l-j)
                t = get_trace2(-d,new_d)

                board[i][j] = t

                # print((i,j), end, t)
    return board



def part2(data):
    # Solve part 2 using the parsed input.
    board = deduce_board(data)

    # for l in board:
    #     print(l)
    
    for j in range(6):
        board = findblocks(board)
        board = deduce_board(board)

    # for l in board:
        # print(l)

    return time2print(board)


def main():
    script = Path(__file__).resolve()
    if script.parent.name != "aux":
        sys.path.insert(0, str(script.parents[2] / "aux"))
    from aoc import read_input

    data = parsing(read_input(script, description=__doc__))
    print(f"Answer to part 1: {part1(data)}")
    data = parsing(read_input(script, description=__doc__))
    print(f"Answer to part 2: {part2(data)}")


if __name__ == "__main__":
    main()
