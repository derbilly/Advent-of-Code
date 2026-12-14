#!/usr/bin/env python
import sys

def main():
    rooms = get_puzzle_input()
    for name, room in rooms.items():
        print(f"Room '{name}':")
        print()
        room.display_room(recursion_level = 0)
        print()
        room.display_room(recursion_level = 1)
        print()
        print()
    #
    # find paths for each direction

def get_puzzle_input():
    rooms = {}
    schematics = sys.stdin.read().split('\n\n\n') # 2 empty lines as delimiter
    for schematic in schematics:
        name, recursive, mundane = schematic.split('\n\n') # empty line
        name = name.split('"')[1]
        recursive = [list(row) for row in recursive.splitlines()]
        mundane = [list(row) for row in mundane.splitlines()]
        rooms[name] = Room(name, recursive, mundane)
    return rooms

class Room():
    def __init__(self, name, recursive, mundane):
        self.name = name
        self.recursive = recursive
        self.mundane = mundane
        self.paths = []
        self.pathlengths = []

    def display_room(self, recursion_level = 0, path = None):
        my_path = []
        if path is not None:
            my_path = self.paths[recursion_level].get(path, None)
        if recursion_level == 0:
            for i, row in enumerate(self.mundane):
                print(''.join([loc if (i, j) not in my_path else 'O' for j, loc in enumerate(row)]))
        elif recursion_level > 0:
            for i, row in enumerate(self.recursive):
                print(''.join([loc if (i, j) not in my_path else 'O' for j, loc in enumerate(row)]))
    
    def solve_mundane(self):
        height = len(self.mundane)
        width = len(self.mundane[0])
        # wn
        my_path = [(height // 2, 0)]
        target = (0, width // 2)
        # we
        # ws
        # ne
        # ns
        # se

        # return path as dict: keys:wn ws we ns ne se, vals: num_steps to traverse
        pass

    def solve_recursive(self, rooms, recursion_level):
        pass


if __name__ == '__main__':
    main()


