""" Advent of Code 2022 -- Day 05 -- """

import copy


def parse_cargo(drawing):
    rows = drawing.splitlines()
    cargo = [[] for _ in rows[-1].split()]
    for row in reversed(rows[:-1]):
        for stack, crate in zip(cargo, row[1::4]):
            if crate != ' ':
                stack.append(crate)
    return cargo


def print_cargo(cargo):
    solution = []
    for j, stack in enumerate(cargo, start=1):
        print(f'Stack {j}: {stack}')
        solution.append(stack[-1])
    print(f'The solution is {solution}')

def move_crate(cargo, fr, to, num):
    for i in range(num):
        crate = cargo[fr-1].pop()
        cargo[to-1].append(crate)

def move_crates(carg, fr, to, num):
    carg[to-1].extend(carg[fr-1][-num:].copy())
    carg[fr-1] = carg[fr-1][:-num]


def parse_moves(data):
    moves = []
    for line in data.splitlines():
        words = line.split()
        move = []
        for word in words:
            if word.isnumeric():
                move.append(int(word))
        moves.append(move)
    return moves

with open('input.txt', 'r') as file:
    drawing, instructions = file.read().split('\n\n', 1)

cargo = parse_cargo(drawing)
cargo2 = copy.deepcopy(cargo)
moves = parse_moves(instructions)

print_cargo(cargo)
for move in moves:
    move_crate(cargo, move[1], move[2], move[0])
     
print_cargo(cargo)

print('Part II')

print_cargo(cargo2)

for move in moves:
    move_crates(cargo2, move[1], move[2], move[0])
    
# print(cargo2)
print_cargo(cargo2)


