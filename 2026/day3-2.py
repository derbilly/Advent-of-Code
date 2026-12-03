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
    squares = 0
    for sq_x in range(1, min(num_rows - row, num_cols - col)):
        for sq_y in range(min(col + 1, num_rows - row - sq_x)):

            if (puzzle_input[row + sq_y][col + sq_x] == '#' and # up right
                    puzzle_input[row + sq_x + sq_y][col + sq_x - sq_y] == '#' and # down right
                    puzzle_input[row + sq_x][col - sq_y] == '#'): # down left
                squares += 1
                print(f"Found square ({sq_x}, {sq_y}) at ({row}, {col})!")
    return squares

if __name__ == '__main__':
    main()
