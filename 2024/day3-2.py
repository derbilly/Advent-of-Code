#!/usr/bin/env python
import re
import sys

problem_input = sys.argv[1]

def main():
    result = 0
    with open(problem_input, 'r') as f:
        content = f.read()
    print(content)
    valid = True
    remainder = content
    while len(remainder) > 0:
        if valid:
            segment, discard, remainder = remainder.partition("don't()")
            print("=====================")
            print("=== VALID SEGMENT ===")
            print(segment)
            print("=====================")
            result += process_segment(segment)
            valid = False
        else:
            segment, discard, remainder = remainder.partition("do()")
            print("=====================")
            print("== INVALID SEGMENT ==")
            print(segment)
            print("=====================")
            valid = True
    print(f"Result is {result}")
    
def process_segment(segment):
    result = 0
    matches = re.findall(r"mul\((\d{1,3}),(\d{1,3})\)", segment)
    for match in matches:
        print(match)
        result += int(match[0]) * int(match[1])
    print(f"Segment result it {result}")
    return result
    
if __name__ == '__main__':
    main()
