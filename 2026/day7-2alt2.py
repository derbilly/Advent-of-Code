#!/usr/bin/env python
import sys
FOUND = {}
def main():
    instructions = get_puzzle_input()
    print(find_location('SHOVEL', instructions))

def get_puzzle_input():
    raw_instructions = sys.stdin.read().splitlines()
    direct_instructions = []
    other_instructioins = []
    reverse_instructions = []
    for instruction in raw_instructions:
        if " at " in instruction:
            direct_instructions.append(instruction.replace(" is ",''))
            # dest at coords
        elif " from " in instruction:
            destination, rest = instruction.split(" is ")
            coords, source = rest.split(" from ")
            x, y = [int(num) for num in coords.split(',')]
            other_instructions.append(f"{destination} from {x},{y} {source}")
            reverse_instructions.append(f"{source} from {-x},{-y} {destination}")
            
            instruction = instruction.replace(" from ", '')
            instruction = instruction.replace(" is ", " from ")
            # dest from coords source
            other_instructions.append(instruction)
        elif " between " in instruction:
            instruction = instruction.replace(" from ", '')
            instruction = instruction.replace(" is ", " from ")
            # dest between source1 source2
            other_instructions.append(instruction)

def find_location(location, instructions):
    if location in FOUND.keys():
        return FOUND[location]
    else:
        direct_instructions = [i for i in instructions if location == i.split(" is ")[0]]
        if direct_instructions:
            instruction = direct_instructions[0]
            if 'at' in instruction:
                x, y = [int(num) for num in instruction.split(' is at ')[1].split(',')]
                instructions.remove(instruction)
            elif 'from' in instruction:
                vector, origin = instruction.split(' is ')[1].split(" from ")
                x1, y1 = find_location(origin, instructions)
                vx, vy = [int(num) for num in vector.split(',')]
                x, y = x1 + vx, y1 + vy
                instructions.remove(instruction)
            elif 'between' in instruction:
                loc1, loc2 = instruction.split(" is between ")[1].split(" and ")
                x1, y1 = find_location(loc1, instructions)
                x2, y2 = find_location(loc2, instructions)
                x, y = (x1 + x2) // 2, (y1 + y2) // 2
                instructions.remove(instruction)
    FOUND[location] = (x, y)
    return x, y
        
if __name__ == "__main__":
    main()
