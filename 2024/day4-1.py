#!/usr/bin/env python
import sys

def main():
    total_matches = 0
    puzzle_input  = sys.stdin.read().splitlines()
    rows = len(puzzle_input)
    cols = len(puzzle_input[0])
    print(f"rows:{rows} cols:{cols}")
    
    
    # horizontal
    print('\n'.join(puzzle_input))
    
    # forward
    num_matches = get_matches(puzzle_input, "XMAS")
    print(f"Found {num_matches} matches")
    total_matches += num_matches
    # backward
    num_matches = get_matches(puzzle_input, "SAMX")
    print(f"Found {num_matches} matches")
    total_matches += num_matches

    # vertical
    vertical = []
    for n in range(cols):
        vertical += [''.join([line[n] for line in puzzle_input])]
    print('\n'.join(vertical))
    
    # forward
    num_matches = get_matches(vertical, "XMAS")
    print(f"Found {num_matches} matches")
    total_matches += num_matches
    # backward
    num_matches = get_matches(vertical, "SAMX")
    print(f"Found {num_matches} matches")
    total_matches += num_matches

    # down diagonal
    down_diag = []
    for n in range(cols-1, 0, -1):
        newline = ''
        icol = n
        irow = 0
        while irow < rows and icol < cols:
            newline += puzzle_input[irow][icol]
            irow += 1
            icol += 1
        down_diag += [newline]
    for n in range(rows):
        newline = ''
        icol = 0
        irow = n
        while irow < rows and icol < cols:
            newline += puzzle_input[irow][icol]
            irow += 1
            icol += 1
        down_diag += [newline]
    print('\n'.join(down_diag))

    # forward
    num_matches = get_matches(down_diag, "XMAS")
    print(f"Found {num_matches} matches")
    total_matches += num_matches
    # backward
    num_matches = get_matches(down_diag, "SAMX")
    print(f"Found {num_matches} matches")
    total_matches += num_matches


    # up diagonal
    up_diag = []
    for n in range(rows-1):
        icol = 0
        irow = n
        newline = ''
        while irow >= 0 and icol < cols:
            newline += puzzle_input[irow][icol]
            irow -= 1
            icol += 1
        up_diag += [newline]
    for n in range(cols):
        icol = n
        irow = rows-1
        newline = ''
        while irow >= 0 and icol < cols:
            newline += puzzle_input[irow][icol]
            irow -= 1
            icol += 1
        up_diag += [newline]
    print('\n'.join(up_diag))

    # forward
    num_matches = get_matches(up_diag, "XMAS")
    print(f"Found {num_matches} matches")
    total_matches += num_matches
    # backward
    num_matches = get_matches(up_diag, "SAMX")
    print(f"Found {num_matches} matches")
    total_matches += num_matches


    print(f"Total matches = {total_matches}")

def get_matches(puzzle_map, target_text):
    num_matches = 0
    for line in puzzle_map:
        num_matches += line.count(target_text)
    return num_matches

if __name__ == '__main__':
    main()
