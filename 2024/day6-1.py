#!/usr/bin/env python
import sys
import itertools
import time

DEBUG = False
def main():
    floormap = get_puzzle_input()
    guard = Guard(floormap)
    guard.display_room()
    print(f"position:{guard.position} orientation:{guard.orientation}")
    while not guard.exited:
        guard.move()
        guard.display_room() if DEBUG else 0
        time.sleep(0.2) if DEBUG else 0
    guard.display_room()
    print(f"Number of locations covered: {guard.get_locations_covered()}")

def get_puzzle_input():
    return sys.stdin.read().splitlines()

class Guard():
    turn_sequence = '^>v<'
    # turn_sequence = itertools.cycle('^>v<')

    def __init__(self, floormap):
        self.create_floormap(floormap)
        self.height = len(self.floormap)
        self.width = len(self.floormap[0])
        self.find_guard()
        self.exited = False
    
    def create_floormap(self, floormap):
        self.floormap = []
        for row in floormap:
            self.floormap.append(list(row))
        
    def find_guard(self):
        for ri, row in enumerate(self.floormap):
            for ci, char in enumerate(row):
                if char in self.turn_sequence:
                    self.orientation = char
                    self.position = [ri, ci]
                    return

    def move(self):
        if self.orientation == '^': # move north
            if self.position[0] == 0: # at edge > exit room
                self.floormap[self.position[0]][self.position[1]] = 'X'
                self.exited = True
            elif self.floormap[self.position[0] - 1][self.position[1]] == '#': # blocked
                self.turn()
            else:
                self.floormap[self.position[0]][self.position[1]] = 'X'
                self.position[0] -= 1
                self.floormap[self.position[0]][self.position[1]] = self.orientation
        elif self.orientation == '>': # move east
            if self.position[1] == self.width - 1: # at edge > exit room
                self.floormap[self.position[0]][self.position[1]] = 'X'
                self.exited = True
            elif self.floormap[self.position[0]][self.position[1] + 1] == '#': # blocked
                self.turn()
            else:
                self.floormap[self.position[0]][self.position[1]] = 'X'
                self.position[1] += 1
                self.floormap[self.position[0]][self.position[1]] = self.orientation
        elif self.orientation == 'v': # move south
            if self.position[0] == self.height - 1: # at edge > exit room
                self.floormap[self.position[0]][self.position[1]] = 'X'
                self.exited = True
            elif self.floormap[self.position[0] + 1][self.position[1]] == '#': # blocked
                self.turn()
            else:
                self.floormap[self.position[0]][self.position[1]] = 'X'
                self.position[0] += 1
                self.floormap[self.position[0]][self.position[1]] = self.orientation
        elif self.orientation == '<': # move west
            if self.position[1] == 0: # at edge > exit room
                self.floormap[self.position[0]][self.position[1]] = 'X'
                self.exited = True
            elif self.floormap[self.position[0]][self.position[1] - 1] == '#': # blocked
                self.turn()
            else:
                self.floormap[self.position[0]][self.position[1]] = 'X'
                self.position[1] -= 1
                self.floormap[self.position[0]][self.position[1]] = self.orientation

    def turn(self):
        turn_index = self.turn_sequence.index(self.orientation)
        self.orientation = self.turn_sequence[(turn_index + 1) % len(self.turn_sequence)]

    def display_room(self):
        print('+' + '-' * self.width + '+')
        for row in self.floormap:
            print('|' + ''.join(row) + '|')
        print('+' + '-' * self.width + '+')

    def get_locations_covered(self):
        all_locations = [char for row in self.floormap for char in row]
        return all_locations.count('X')

if __name__ == "__main__":
    main()

