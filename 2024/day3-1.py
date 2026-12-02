#!/usr/bin/env python
import re
import sys

problem_input = sys.argv[1]

def main():
    result = 0
    with open(problem_input, 'r') as f:
        content = f.read()
    matches = re.findall(r"mul\((\d{1,3}),(\d{1,3})\)", content)
    for match in matches:
        result += int(match[0]) * int(match[1])
    print(f"Result it {result}")
    
if __name__ == '__main__':
    main()
