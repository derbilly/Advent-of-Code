#!/usr/bin/env python
import sys
import copy

def main():
    regions = get_puzzle_input()
    for region in regions:
        region.display_grid()
        print(region)

class Region():
    def __init__(self, region_text):
        self.grid = [list(line) for line in region_text.splitlines()]
        self.height = len(self.grid)
        self.width = len(self.grid[0])
        self.find_robots()
        self.find_shelters()
        self.paths = []

    def __str__(self):
        return f"{self.height}X{self.width} region.\nRobots at {self.robots}\nShelters at {self.shelters}"

    def display_grid(self):
        print('+--' + self.width * '-' + '--+')
        print('+  ' + self.width * ' ' + '  +')
        for row in self.grid:
            print('|  ' + ''.join(row) + '  |')
        print('+  ' + self.width * ' ' + '  +')
        print('+--' + self.width * '-' + '--+')

    def find_robots(self):
        self.robots = []
        for i, row in enumerate(self.grid):
            for j, loc in enumerate(row):
                if loc == '@':
                    self.robots.append((i, j))

    def find_shelters(self):
        self.shelters = []
        for i, row in enumerate(self.grid):
            for j, loc in enumerate(row):
                if loc == 'S':
                    self.shelters.append((i, j))

    def find_paths(self):
        for i, j in self.robots:
            self.find_path(i, j, copy.deepcopy(self.grid))

    def find_path(self, i, j, grid):



        # for each possible step

def get_puzzle_input():
    return [Region(region_text) for region_text in sys.stdin.read().split('\n\n')]

if __name__ == '__main__':
    main()
