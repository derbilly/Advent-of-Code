#!/usr/bin/env python
import sys

waypoint_sequence = "roygbv"
program_input_file = sys.argv[1]

def main():
    with open(program_input_file, 'r') as f:
        program_input = f.read()
    program_input = program_input.strip()
    print(program_input)

    total_distance = 0
    current_waypoint = 'r'
    for next_waypoint in program_input:
        #print(f"distance:{total_distance} current:{current_waypoint} next:{next_waypoint}")
        total_distance += get_distance(current_waypoint, next_waypoint)
        current_waypoint = next_waypoint
    print(f"Total distance: {total_distance}")

def get_distance(current_waypoint, next_waypoint):
    raw_distance = waypoint_sequence.index(next_waypoint) - waypoint_sequence.index(current_waypoint)
    return raw_distance if raw_distance > 0 else raw_distance + len(waypoint_sequence)

if __name__ == "__main__":
    main()

