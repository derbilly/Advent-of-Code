#!/usr/bin/env python
import sys
import time

DEBUG = False
time_delay = 0.02

def main():
    floormap = get_puzzle_input()
    # run unmodified map to get the path
    guard = Guard(floormap.copy())
    guard.display_room() if DEBUG else 0
    print(f"position:({guard.row}, {guard.col}) orientation:{guard.orientation}") if DEBUG else 0
    while not guard.exited:
        guard.move()
        guard.display_room() if DEBUG else 0
        time.sleep(time_delay) if DEBUG else 0

    guard.display_room()
    num_locations, rows, cols = guard.get_locations_covered()
    print(f"Number of locations covered: {num_locations}")

    # now try blocking the path to create a loop
    num_loops = 0
    for row, col in zip(rows, cols):
        modified_map = floormap.copy()
        if modified_map[row][col] in '^>v<':
            continue # skip the start location
        modified_map[row] = modified_map[row][:col] + '#' + modified_map[row][col + 1:]
        # simulate and check if it loops
        guard = Guard(modified_map)
        guard.display_room() if DEBUG else 0
        while not guard.exited:
            guard.move()
            guard.display_room() if DEBUG else 0
            if guard.looped:
                print("Looping") if DEBUG else 0
                time.sleep(1) if DEBUG else 0
                num_loops += 1
                break
            time.sleep(time_delay) if DEBUG else 0

        guard.display_room() if DEBUG or guard.looped else 0
        num_locations, rows, cols = guard.get_locations_covered()
        print(f"Number of locations covered: {num_locations}") if DEBUG else 0
    print(f"Number of loops: {num_loops}")


def get_puzzle_input():
    return sys.stdin.read().splitlines()

class Guard():
    turn_sequence = '^>v<'

    def __init__(self, floormap):
        self.create_floormap(floormap)
        self.height = len(self.floormap)
        self.width = len(self.floormap[0])
        self.find_guard()
        self.exited = False
        self.looped = False
    
    def create_floormap(self, floormap):
        self.floormap = []
        for row in floormap:
            self.floormap.append(list(row))
        
    def find_guard(self):
        for ri, row in enumerate(self.floormap):
            for ci, char in enumerate(row):
                if char in self.turn_sequence:
                    self.orientation = self.turn_sequence.index(char)
                    self.row = ri
                    self.col = ci
                    self.record_path()
                    return

    def at_edge(self):
        if self.orientation == 0 and self.row == 0:
            return True
        elif self.orientation == 1 and self.col == self.width - 1:
            return True
        elif self.orientation == 2 and self.row == self.height - 1:
            return True
        elif self.orientation == 3 and self.col == 0:
            return True
        return False

    def move(self):
        if self.at_edge():
            self.exited = True
        elif self.look_ahead() == '#': # blocked!
            self.turn()
        else:
            self.forward()

    def forward(self):
        if self.orientation == 0:
            self.row -= 1
        elif self.orientation == 1:
            self.col += 1
        elif self.orientation == 2:
            self.row += 1
        elif self.orientation == 3:
            self.col -= 1
        self.record_path()

    def get_value(self):
        return self.floormap[self.row][self.col]

    def look_ahead(self):
        if self.orientation == 0:
            return self.floormap[self.row - 1][self.col]
        elif self.orientation == 1:
            return self.floormap[self.row][self.col + 1]
        elif self.orientation == 2:
            return self.floormap[self.row + 1][self.col]
        elif self.orientation == 3:
            return self.floormap[self.row][self.col - 1]

    def set_value(self, value):
        self.floormap[self.row][self.col] = value
        
    def record_path(self):
        current_value = self.floormap[self.row][self.col]
        if isinstance(current_value, int):
            if current_value & 2**self.orientation:
                self.looped = True
            self.set_value(current_value | 2**self.orientation)
        else:
            self.set_value(2**self.orientation)

    def turn(self):
        self.orientation = (self.orientation + 1) % len(self.turn_sequence)
        self.floormap[self.row][self.col] |= 2**self.orientation

    def display_room(self):
        print('+' + '-' * (self.width + 2) + '+')
        for ri, row in enumerate(self.floormap):
            display_row = row.copy()
            if ri == self.row:
                display_row[self.col] = self.turn_sequence[self.orientation]
            for i, val in enumerate(display_row):
                if val in (1, 4, 5):
                    display_row[i] = '|'
                elif val in (2, 8, 10):
                    display_row[i] = '-'
                elif val in (3, 9, 11, 6, 12, 14, 7, 13, 15):
                    display_row[i] = '+'
            print('| ' + ''.join(display_row) + ' |')
        print('+' + '-' * (self.width + 2) + '+')

    def get_locations_covered(self):
        rows = []
        cols = []
        for ri, row in enumerate(self.floormap):
            for ci, val in enumerate(row):
                if isinstance(val, int):
                    rows.append(ri)
                    cols.append(ci)
        return len(rows), rows, cols

if __name__ == "__main__":
    main()

