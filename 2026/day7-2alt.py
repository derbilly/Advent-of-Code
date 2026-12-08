#!/usr/bin/env python
import sys
FOUND = {}
def main():
    instructions = get_puzzle_input()
    print(find_location('SHOVEL', instructions))

def get_puzzle_input():
    return sys.stdin.read().splitlines()

def find_location(location, instructions):
    if location in FOUND.keys():
        return FOUND[location]
    else:
        my_instructions = [i for i in instructions if location in i.split()]
        try:
            instruction = next(i for i in instructions if location == i.split()[0])
        except StopIteration:
            instruction = my_instructions[0]
        print(location)
        print(instruction)
        print(my_instructions)
        if 'at' in instruction:
            x, y = [int(num) for num in instruction.split(' is at ')[1].split(',')]
            instructions.remove(instruction)
        elif 'from' in instruction:
            destination, rest = instruction.split(' is ')
            coords, source = rest.split(' from ')
            vx, vy = [int(num) for num in coords.split(',')]
            if location == destination:
                x1, y1 = find_location(source, instructions)
                x, y = x1 + vx, y1 + vy
            elif location == source:
                x1, y1 = find_location(destination, instructions)
                x, y = x1 - vx, y1 - vy
            instructions.remove(instruction)
        elif 'between' in instruction:
            destination, rest = instruction.split(' is between ')
            source1, source2 = rest.split(' and ')




            loc1, loc2 = instruction.split(" is between ")[1].split(" and ")
            x1, y1 = find_location(loc1, instructions)
            x2, y2 = find_location(loc2, instructions)
            x, y = (x1 + x2) // 2, (y1 + y2) // 2
            instructions.remove(instruction)
    FOUND[location] = (x, y)
    return x, y
        
if __name__ == "__main__":
    main()
