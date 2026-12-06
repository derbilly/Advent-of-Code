#!/usr/bin/env python
import sys
import time

DEBUG = True

def main():
    floormap = get_puzzle_input()
    guard = Guard(floormap)
    guard.display_room()
    print(f"position:({guard.row}, {guard.col}) orientation:{guard.orientation}")
    while not guard.exited:
        guard.move()
        guard.display_room() if DEBUG else 0
        time.sleep(0.1) if DEBUG else 0

    guard.display_room()
    print(f"Number of locations covered: {guard.get_locations_covered()}")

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
        print(f"Orientation: {self.orientation} {0} {self.orientation == 0}")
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
            self.set_value(current_value | 2**self.orientation)
        else:
            self.set_value(2**self.orientation)

    def turn(self):
        self.orientation = (self.orientation + 1) % len(self.turn_sequence)
        self.floormap[self.row][self.col] |= 2**self.orientation

    def display_room(self):
        print('+' + '-' * (self.width + 2) + '+')
        for ri, row in enumerate(self.floormap):
            if ri == self.row:
                display_row = row.copy()
                display_row[self.col] = self.turn_sequence[self.orientation]
            else:
                display_row = row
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
        all_locations = ['X' if isinstance(char, int) else char for row in self.floormap for char in row]
        return all_locations.count('X')

if __name__ == "__main__":
    main()

