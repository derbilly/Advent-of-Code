#!/usr/bin/env python
import sys
import math

def main():
    antenna_map, antennas = get_puzzle_input()
    print_antenna_map(antenna_map)
    width = len(antenna_map[0])
    height = len(antenna_map)

    for freq in antennas.keys():
        for n, nloc in enumerate(antennas[freq]):
            for m, mloc in enumerate(antennas[freq]):
                if m == n:
                    continue
                divisor = math.gcd(mloc[0] - nloc[0], mloc[1] - nloc[1])
                vector = (mloc[0] - nloc[0]) // divisor, (mloc[1] - nloc[1]) // divisor
                row, col = nloc
                while is_inbounds(row, col, width, height):
                    antenna_map[row][col] = '#'
                    row += vector[0]
                    col += vector[1]

    # count antinodes
    num_antinodes = 0
    for row in antenna_map:
        num_antinodes += row.count('#')
    print_antenna_map(antenna_map)
    print(f"{num_antinodes} anti-nodes")

def is_inbounds(row, col, width, height):
    if row < 0:
        return False
    if col < 0:
        return False
    if row >= height:
        return False
    if col >= width:
        return False
    return True

def print_antenna_map(antenna_map):
    print('+' + '-' * (len(antenna_map[0]) + 2) + '+')
    for row in antenna_map:
        print('| ' + ''.join(row) + ' |')
    print('+' + '-' * (len(antenna_map[0]) + 2) + '+')
    print()
    
def get_puzzle_input():
    antenna_map = []
    antennas = dict()
    for line in sys.stdin.read().splitlines():
        antenna_map.append(list(line))
    for ri, row in enumerate(antenna_map):
        for ci, char in enumerate(row):
            if char != '.':
                locs = antennas.get(char, [])
                antennas[char] = locs + [(ri,ci)]
    return antenna_map, antennas

if __name__ == "__main__":
    main()
