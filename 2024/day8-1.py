#!/usr/bin/env python
import sys

def main():
    antenna_map, antennas = get_puzzle_input()
    print_antenna_map(antenna_map)
    # print('\n'.join(f"{k}:{v}" for k, v in antennas.items()))
    width = len(antenna_map[0])
    height = len(antenna_map)

    for freq in antennas.keys():
        for n, nloc in enumerate(antennas[freq]):
            for m, mloc in enumerate(antennas[freq]):
                # print(f"{freq} ({nloc[0]},{nloc[1]})>({mloc[0]},{mloc[1]})")
                if m == n:
                    continue
                vector = mloc[0] - nloc[0], mloc[1] - nloc[1]
                if mloc[0] + vector[0] < 0 or \
                        mloc[0] + vector[0] >= height or \
                        mloc[1] + vector[1] < 0 or \
                        mloc[1] + vector[1] >= width:
                    # print("out of bounds")
                    pass
                else:
                    antenna_map[mloc[0] + vector[0]][mloc[1] + vector[1]] = '#'
                # print_antenna_map(antenna_map)

    num_antinodes = 0
    for row in antenna_map:
        num_antinodes += row.count('#')
    print_antenna_map(antenna_map)
    print(f"{num_antinodes} anti-nodes")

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
