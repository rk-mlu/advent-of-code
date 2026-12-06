"""Advent of Code 2026 -- Day 05."""

from pathlib import Path
import sys

def parsing(data):
    tokens = data.split(' ')
    buttons = dict()

    for token in tokens:
        # print(token)
        if '*' in token:
            m = int(token[2:-1])
            buttons[token] = multiplier(m)
        elif '/' in token:
            m = int(token[2:-1])
            buttons[token] = divider(m)
        elif 'bksp' in token:
            buttons[token] = divider(10)
        elif '->' in token:
            buttons[token] = substitute(token[1], token[4])
        elif 'oct' in token:
            buttons[token] = oct
        else :
            m = int(token[1:-1])
            buttons[token] = adder(m)

    return tokens, buttons

def multiplier(m):
    def apply(x):
        return m*x
    return apply

def divider(m):
    def apply(x):
        return x // m
    return apply

def adder(m):
    def apply(x):
        return 10*x + m
    return apply

def substitute(A, B):
    a = int(A)
    b = int(B)

    def apply(x):
        q, r = divmod(x, 10)

        if r == a:
            out = b
        else :
            out = r

        e = 0
        while q > 0:
            q, r = divmod(q, 10)
            e += 1
            if r == a:
                out += b*10**e
            else :
                out += r*10**e
        return out
    return apply

def oct(x):
    q, r = divmod(x, 8)
    out = r
    e = 0
    while q > 0:
        q, r = divmod(q, 8)
        e += 1
        out += r*10**e
    return out

def safety(f, x):
    n = f(x)
    if n >= 10000:
        return x
    else :
        return n


def part1(data):
    # Solve part 1 using the parsed input.
    tokens, buttons = data

    state = 0
    
    def all_numbers(state, moves):
        numbers = set()
        numbers.add(state)
        for token in tokens:
            numbers.add(buttons[token](state))
        if moves > 1:
            new_numbers = set()
            for n in numbers:
                new_numbers = new_numbers.union(all_numbers(n, moves-1))
            numbers = new_numbers
        return numbers

    nums = all_numbers(state, 3)
    # print(nums)

    res = 0
    for n in nums:
        res += n

    return res


def part2(data):
    # Solve part 2 using the parsed input.
    tokens, buttons = data

    state = 0

    memory = dict()
        
    def all_numbers(state, moves):
        
        if (state, moves) in memory.keys():
            return memory[(state, moves)]
        else :
            numbers = set()
            numbers.add(state)
            for token in tokens:
                numbers.add(safety(buttons[token], state))
            if moves > 1:
                new_numbers = set()
                for n in numbers:
                    new_numbers = new_numbers.union(all_numbers(n, moves-1))
                numbers = new_numbers
            memory[(state,moves)] = numbers
            return numbers

    nums = all_numbers(state, 16)
    # print(nums)

    res = 0
    for n in nums:
        res += n

    return res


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
