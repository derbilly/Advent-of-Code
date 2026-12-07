#!/usr/bin/env python
import sys

def main():
    instructions = get_puzzle_input()
    for location, instruction in instructions.items():
        print(f"{location}\t{instruction}")
    print(find_location('SHOVEL', instructions))

def get_puzzle_input():
    instructions = dict()
    for line in sys.stdin.read().splitlines():
        location, instruction = line.split(" is ")
        instructions[location] = instruction
    return instructions

def find_location(location, instructions):
    instruction = instructions[location]
    if 'at' in instruction:
        x, y = [int(num) for num in instruction[3:].split(',')]
    elif 'from' in instruction:
        vector, origin = instruction.split(" from ")
        x1, y1 = find_location(origin, instructions)
        vx, vy = [int(num) for num in vector.split(',')]
        x, y = x1 + vx, y1 + vy
    elif 'between' in instruction:
        loc1, loc2 = instruction[8:].split(" and ")
        x1, y1 = find_location(loc1, instructions)
        x2, y2 = find_location(loc2, instructions)
        x, y = (x1 + x2) // 2, (y1 + y2) // 2
    return x, y
        
if __name__ == "__main__":
    main()
