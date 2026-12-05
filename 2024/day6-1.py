#!/usr/bin/env python
import sys
import itertools

def main():
    floormap = get_puzzle_input()
    guard = Guard(floormap)
    guard.display_room()
    print(f"position:{guard.position} orientation:{guard.orientation}")

def get_puzzle_input():
    return sys.stdin.read().splitlines()

class Guard():
    turn_sequence = itertools.cycle('^>v<')

    def __init__(self, floormap):
        self.floormap = floormap
        self.height = len(self.floormap)
        self.width = len(self.floormap[0])
        self.position, self.orientation = self.find_guard()
        self.exited = False
    
    def find_guard(self):
        return [0, 0], '^'

    def move(self):
        if self.orientaiton == '^': # move up
            if self.position[0] == 0: # at edge > exit room
                self.floormap[self.position[0]][self.position[1]] = 'X'
                self.exited = True
            elif self.floormap[self.position[0] - 1][self.position[1]] == '#': # blocked
                self.turn()
            else:
                self.floormap[self.position[0]][self.position[1]] = 'X'
                self.floormap[self.position[0] - 1][self.position[1]] = self.orientation
            elif


        pass

    def turn(self):
        pass

    def display_room(self):
        print('\n'.join(self.floormap))
        
if __name__ == "__main__":
    main()

