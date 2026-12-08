#!/usr/bin/env python
import sys

def main():
    seed = sys.stdin.readline().strip().split()[1]
    start = int(sys.stdin.readline().strip().split()[2]) + 100000000000000
    length = int(sys.stdin.readline().strip().split()[2])
    print(f"seed:{seed} start:{start} length:{length}")

    string = seed
    N = 1

    # f(L + x(x-1)/2) = f(x)
    while len(string) < start + length - 1:
        string = string + string[N - 1: N - 1 + N][::-1]
        # print(string)
        N += 1

    print(string[start - 1: start - 1 + length])


if __name__ == '__main__':
    main()
