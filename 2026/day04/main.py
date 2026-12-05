from pathlib import Path
import sys
# from collections import Counter
from itertools import cycle

def parsing(data):
    return data.splitlines()

def compare(mask, code):
    mask_l = [c for c in mask]
    ans = True
    for j, c in zip(cycle(range(len(mask))), code):
        m = mask_l[j]
        
        if m == '?':
            mask_l[j] = c # set value for ?
            continue
        elif c != '?' and m != c:
            return False
    return ans

def part1(data):
    # Solve part 1 using the parsed input.
    count = 0

    for code in data:
        letters = set(code)

        if len(letters) <= 1:
            count += 1
            print(code, 1)
            continue
        else:
            min_length = len(letters)
            has_qm = '?' in letters
            
            if has_qm:
                min_length -= 1
            
            for k in range(min_length, len(code)):
                mask = code[:k]
                if compare(mask, code[k:]):
                    print(code, k)
                    count += k
                    break
            else:
                print(code, len(code))
                count += len(code)
    return count


def part2(data):
    # Solve part 2 using the parsed input.
    count = 0
    code = ""
    for line in data:
        code += line
    # print(code)
    letters = set(code)

    min_length = len(letters)
    has_qm = '?' in letters

    if has_qm:
        min_length -= 1
        
    for k in range(min_length, len(code)):
        mask = code[:k]
        if compare(mask, code[k:]):
            print(code, k)
            count += k
            break
    else:
        print(code, len(code))
        count += len(code)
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
