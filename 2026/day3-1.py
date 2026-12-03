#!/usr/bin/env python
import sys

puzzle_input = sys.stdin.read().splitlines()
num_rows = len(puzzle_input)
num_cols = len(puzzle_input[0])
def main():
    num_squares = 0
    for line in puzzle_input:
        print(line)

    for row in range(num_rows - 1):
        for col in range(num_cols - 1):
            if puzzle_input[row][col] == '#':
                num_squares += check_squares(row, col)
    print(f"{num_squares} total squares found!")

def check_squares(row, col):
    max_size = min(num_cols - col, num_rows - row)
    squares = 0
    for square_size in range(2,max_size + 1):
        if (puzzle_input[row + square_size - 1][col + square_size - 1] == '#' and
                puzzle_input[row][col + square_size - 1] == '#' and
                puzzle_input[row + square_size - 1][col] == '#'):
            squares += 1
            print(f"Found {square_size}X{square_size} square at ({row}, {col})!")
    return squares

if __name__ == '__main__':
    main()
