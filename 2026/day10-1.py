#!/usr/bin/env python
import sys
import copy

def main():
    regions = get_puzzle_input()
    prod_total_steps = 1
    for region in regions:
        region.display_grid()
        print(region)
        total_steps = 0
        for robot in region.robots:
            # print(robot)
            if robot.find_path():
                robot.plot_path()
                print(f"{robot} {len(robot.path) - 1} steps")
                # print(robot.path)
                total_steps += len(robot.path) - 1
            else:
                print(f"{robot} did not find path")
        region.display_grid()
        print(f"Total steps = {total_steps}")
        prod_total_steps *= total_steps
        print()
    print(f"Product of steps = {prod_total_steps}")

class Region():
    def __init__(self, region_text):
        self.grid = [list(line) for line in region_text.splitlines()]
        self.height = len(self.grid)
        self.width = len(self.grid[0])
        self.robots = []
        self.shelters = []
        self.find_robots()
        self.find_shelters()

    def __str__(self):
        return f"Region {self.height}X{self.width}\nRobots {', '.join([str(r) for r in self.robots])}\nShelters {', '.join([str(s) for s in self.shelters])}"

    def display_grid(self):
        print('+--' + self.width * '-' + '--+')
        print('|  ' + self.width * ' ' + '  |')
        for row in self.grid:
            print('|  ' + ''.join(row) + '  |')
        print('|  ' + self.width * ' ' + '  |')
        print('+--' + self.width * '-' + '--+')

    def find_robots(self):
        for i, row in enumerate(self.grid):
            for j, loc in enumerate(row):
                if loc == '@':
                    self.robots.append(Robot(self, i, j))

    def find_shelters(self):
        for i, row in enumerate(self.grid):
            for j, loc in enumerate(row):
                if loc == 'S':
                    self.shelters.append((i, j))

    def get_loc(self, loc):
        return self.grid[loc[0]][loc[1]]

    def set_loc(self, loc, val):
        self.grid[loc[0]][loc[1]] = val

class Robot():
    def __init__(self, region, i, j):
        self.region = region
        self.path = [(i, j)]

    def __str__(self):
        return f"{self.path[0]}"

    def get_loc(self, loc):
        return self.region.get_loc(loc)

    def set_loc(self, loc, val):
        self.region.set_loc(loc, val)

    def find_path(self):
        # print('finding ', end='')
        # print(self.path)
        if self.get_loc(self.path[-1]) == 'S':
            return True
        # find next locations
        all_directions = [(1,0), (-1,0), (0,1), (0,-1)]
        nextlocs = []
        for d in all_directions:
            nextloc = (self.path[-1][0] + d[0], self.path[-1][1] + d[1])
            if self.get_loc(nextloc) in '.S' and nextloc not in self.path:
                nextlocs.append(nextloc)
        if len(nextlocs) == 0:
            return False
        for nextloc in nextlocs:
            self.path.append(nextloc)
            if self.find_path():
                return True
            else:
                del self.path[-1]
        # ran out of options
        return False

    def plot_path(self):
        for loc in self.path[1:-1]:
            self.set_loc(loc, 'o')
            


        


def get_puzzle_input():
    return [Region(region_text) for region_text in sys.stdin.read().split('\n\n')]

if __name__ == '__main__':
    main()
