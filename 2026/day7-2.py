#!/usr/bin/env python
import sys

LOCATIONS = {}

def main():
    instructions = get_puzzle_input()
    # print_instructions(instructions)
    at_instructions = []
    from_instructions = []
    between_instructions = []
    for instruction in instructions:
        if 'at' in instruction:
            at_instructions.append(instruction)
        elif 'from' in instruction:
            from_instructions.append(instruction)
        elif 'between' in instruction:
            between_instructions.append(instruction)
    for instruction in at_instructions:
        # print(instruction)
        loc, coords = instruction.split(" is at ")
        x, y = [int(num) for num in coords.split(',')]
        LOCATIONS[loc] = (x, y)
    print(f"num locations found so far: {len(LOCATIONS.keys())}")
    print(f"between instructions left: {len(between_instructions)}")
    print(f"from instructions left: {len(from_instructions)}")
    instruction_executed = True
    while ('X' not in LOCATIONS.keys()) and instruction_executed:
        instruction_executed = False
        for instruction in from_instructions.copy():
            loc, inst = instruction.split(" is ")
            coords, loc1 = inst.split(" from ")
            if loc not in LOCATIONS.keys() and loc1 in LOCATIONS.keys():
                # find loc from loc1
                vx, vy = [int(num) for num in coords.split(',')]
                x1, y1 = LOCATIONS[loc1]
                x, y = x1 + vx, y1 + vy
                LOCATIONS[loc] = (x, y)
                from_instructions.remove(instruction)
                instruction_executed = True
            elif loc in LOCATIONS.keys() and loc1 not in LOCATIONS.keys():
                # find loc1 from loc
                vx, vy = [int(num) for num in coords.split(',')]
                x0, y0 = LOCATIONS[loc]
                x, y = x0 - vx, y0 - vy
                LOCATIONS[loc1] = (x, y)
                from_instructions.remove(instruction)
                instruction_executed = True
        for instruction in between_instructions.copy():
            loc, inst = instruction.split(" is between ")
            loc1, loc2 = inst.split(" and ")
            if loc in LOCATIONS.keys():
                if loc1 in LOCATIONS.keys() and loc2 not in LOCATIONS.keys():
                    # find loc2 from loc and loc1
                    x1, y1 = LOCATIONS[loc1]
                    x0, y0 = LOCATIONS[loc]
                    x, y = 2*x0 - x1, 2*y0 - y1
                    LOCATIONS[loc2] = (x, y)
                    between_instructions.remove(instruction)
                    instruction_executed = True
                elif loc1 not in LOCATIONS.keys() and loc2 in LOCATIONS.keys():
                    # find loc1 from loc and loc2
                    x2, y2 = LOCATIONS[loc2]
                    x0, y0 = LOCATIONS[loc]
                    x, y = 2*x0 - x2, 2*y0 - y2
                    LOCATIONS[loc1] = (x, y)
                    between_instructions.remove(instruction)
                    instruction_executed = True
                else:
                    # check for from with loc1 and loc2
                    from_inst = get_relative_position(loc1, loc2, from_instructions)
                    if from_inst:
                        print(f'"{instruction}" found "{from_inst}"')
                        LOCATIONS[loc1] = 0,0
                        LOCATIONS[loc2] = 0,0
                        # instruction_executed = True
                    else:
                        print(f'"{instruction}" found NOTHING!')
                        # raise RuntimeError("no instruction")
            elif loc1 in LOCATIONS.keys():
                if loc2 in LOCATIONS.keys():
                    # find loc from loc1 and loc2
                    x1, y1 = LOCATIONS[loc1]
                    x2, y2 = LOCATIONS[loc2]
                    x, y = (x1 + x2) // 2, (y1 + y2) // 2
                    LOCATIONS[loc] = (x, y)
                    between_instructions.remove(instruction)
                    instruction_executed = True
                else:
                    # check for from with loc and loc2
                    from_inst = get_relative_position(loc, loc2, from_instructions)
                    if from_inst:
                        print(f'"{instruction}" found "{from_inst}"')
                        LOCATIONS[loc] = 0,0
                        LOCATIONS[loc2] = 0,0
                        # instruction_executed = True
                    else:
                        print(f'"{instruction}" found NOTHING!')
                        # raise RuntimeError("no instruction")
            elif loc2 in LOCATIONS.keys():
                # check for from with loc and loc1
                from_inst = get_relative_position(loc, loc1, from_instructions)
                if from_inst:
                    print(f'"{instruction}" found "{from_inst}"')
                    LOCATIONS[loc] = 0,0
                    LOCATIONS[loc2] = 0,0
                    # instruction_executed = True
                else:
                    print(f'"{instruction}" found NOTHING!')
                    # raise RuntimeError("no instruction")
        print(f"{'X' in LOCATIONS.keys()} {instruction_executed}")
                
    # print('\n'.join([f"{loc}\t{coords}" for loc,coords in LOCATIONS.items()]))
    print(f"locations {len(LOCATIONS)}")
    print(f"between instructions left: {len(between_instructions)}")
    print(f"from instructions left: {len(from_instructions)}")
    print('X' in LOCATIONS.keys())

def get_relative_position(A, B, instructions):
    for instruction in instructions:
        loc1, inst= instruction.split(" is ")
        coords, loc2 = inst.split(" from ")
        if A in [loc1, loc2]:
            chain = [instruction]
            Ainstructions.append(instruction)
    print(f"{A} <> {B}")
    print(Ainstructions)
    raise RuntimeError('ahhh')

def get_instruction_chain(destination, instructions):



def get_puzzle_input():
    return sys.stdin.read().splitlines()

def print_instructions(instructions):
    for instruction in instructions:
        print(instruction)

if __name__ == "__main__":
    main()
