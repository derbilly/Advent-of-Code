#!/usr/bin/env python
import sys
import math

def main():
    seed = sys.stdin.readline().strip().split()[1]
    start = int(sys.stdin.readline().strip().split()[2]) + 100000000000000
    length = int(sys.stdin.readline().strip().split()[2])
    print(f"seed:{seed} start:{start} length:{length}")

    string = seed
    N = 1
    for pos in range(start, start+length):
        print(get_character(pos, seed), end='')

    print()
    # f(L + x(x-1)/2) = f(x)


def get_character(pos, seed):
    # find num_iterations
    target = pos - 1 - len(seed)
    num_iterations = math.ceil(0.5 * (math.sqrt(8 * (pos - len(seed)) + 1) - 1))
    wordlen = num_iterations * (num_iterations - 1) // 2 + len(seed)
    n = pos - wordlen
    char_to_find = 2*num_iterations - 1 - (n - 1)
    if char_to_find <= len(seed):
        return seed[char_to_find-1]
    return get_character(char_to_find, seed)


if __name__ == '__main__':
    main()
