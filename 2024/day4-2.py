#!/usr/bin/env python
import sys

puzzle_input  = sys.stdin.read().splitlines()
num_rows = len(puzzle_input)
num_cols = len(puzzle_input[0])

def main():
    total_matches = 0
    # print(f"rows:{num_rows} cols:{num_cols}")
    # print('\n'.join(puzzle_input))
    for row_num in range(1, num_rows - 1):
        for col_num in range(1, num_cols - 1):
            if puzzle_input[row_num][col_num] == 'A':
                total_matches += check_xmas(row_num, col_num)
    print(f"{total_matches} X-MASes!")
    
def check_xmas(rownum, colnum):
    # print(f"Checking ({rownum}, {colnum})")
    if puzzle_input[rownum - 1][colnum - 1] == 'M':
        # print("M in NW")
        if puzzle_input[rownum + 1][colnum + 1] != 'S':
            # print("S not in SE :(")
            return 0
    elif puzzle_input[rownum - 1][colnum - 1] == 'S':
        # print("S in NW")
        if puzzle_input[rownum + 1][colnum + 1] != 'M':
            # print("M not in SE :(")
            return 0
    else:
        # print("Nada!")
        return 0
    if puzzle_input[rownum + 1][colnum - 1] == 'M':
        # print("M in SW")
        if puzzle_input[rownum - 1][colnum + 1] == 'S':
            # print("S in NE :)")
            return 1
    elif puzzle_input[rownum + 1][colnum - 1] == 'S':
        # print("S in SW")
        if puzzle_input[rownum - 1][colnum + 1] == 'M':
            # print("M in NE :)")
            return 1
    # print("Ooops!")
    return 0

if __name__ == '__main__':
    main()
