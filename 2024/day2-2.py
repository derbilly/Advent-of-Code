#!/usr/bin/env python
import sys
filename = sys.argv[1]

def main():
    safe_count = 0
    # print(f"opening file, {filename}.")
    with open(filename, 'r') as f:
        for line in f.readlines():
            print()
            print(line, end='')
            print(is_safe(line))
            if is_safe(line):
                safe_count += 1
    print(f"{safe_count} safe sequences")

def is_safe(line):
    min_step_size = 1
    max_step_size = 3
    value_sequence = [int(val) for val in line.strip().split()]
    direction = None
    for value, previous_value in zip(value_sequence[1:], value_sequence[:-1]):
        step_value = value - previous_value
        # print(f"prev:{previous_value} val:{value} dir:{direction} step:{step_value}")
        if direction is None:
            if (step_value >= min_step_size) and (step_value <= max_step_size):
                direction = 1
            elif (-step_value >= min_step_size) and (-step_value <= max_step_size):
                direction = -1
            else:
                # print("unsafe on first step")
                return False
        else:
            if (direction * step_value < min_step_size) or (direction * step_value > max_step_size):
                # print("unsafe")
                return False
    return True

def check_sequence():
    min_step_size = 1
    max_step_size = 3
    dampeners = 1
    while dampeners > 0:



    

if __name__ == '__main__':
    main()




