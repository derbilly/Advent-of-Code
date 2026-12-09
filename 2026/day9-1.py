#!/usr/bin/env python
import sys
import re

def main():
    layout = get_puzzle_input()
    show_layout(layout)
    deduce_traces(layout)
    show_layout(layout)
    print_time = get_microseconds(layout)
    print(f"The partially repaired board will take {print_time} microseconds to print.")

def get_puzzle_input():
    return [list(line) for line in sys.stdin.read().splitlines()]

def show_layout(layout):
    length = len(layout)
    width = len(layout[0])
    print('+' + '-' * (4 + width) + '+')
    print('|' + ' ' * (4 + width) + '|')
    for row in layout:
        print(f"|  {''.join(row)}  |")
    print('|' + ' ' * (4 + width) + '|')
    print('+' + '-' * (4 + width) + '+')

def deduce_traces(layout):
    length = len(layout)
    width = len(layout[0])
    added_trace = True
    while added_trace:
        added_trace = False
        for ri, row in enumerate(layout):
            for ci, loc in enumerate(row):
                if loc != '.':
                    continue
                # North
                if ri == 0 or layout[ri-1][ci] in '#LJ-':
                    north = '#' # blocked
                elif layout[ri-1][ci] in 'F|7':
                    north = '+' # connect
                elif layout[ri-1][ci] == '.':
                    north = '.' # unknown
                # South
                if ri == length - 1 or layout[ri+1][ci] in '#F-7':
                    south = '#' # blocked
                elif layout[ri+1][ci] in 'L|J':
                    south = '+' # connect
                elif layout[ri+1][ci] == '.':
                    south = '.' # unknown
                # East
                if ci == width - 1 or layout[ri][ci+1] in '#|LF':
                    east = '#' # blocked
                elif layout[ri][ci+1] in '-J7':
                    east = '+' # connect
                elif layout[ri][ci+1] == '.':
                    east = '.' # unknown
                # West
                if ci == 0 or layout[ri][ci-1] in '#|J7':
                    west = '#' # blocked
                elif layout[ri][ci-1] in '-LF':
                    west = '+' # connect
                elif layout[ri][ci-1] == '.':
                    west = '.' # unknown
                # deduce trace
                nsew = ''.join([north, south, east, west])
                # print(f"({ri},{ci}) [{nsew}]")
                # L
                if re.match(r'\+[.#]\+[.#]', nsew) or re.match(r'[.+]#[.+]#', nsew):
                    layout[ri][ci] = 'L'
                    added_trace = True
                # J
                elif re.match(r'\+[.#][.#]\+', nsew) or re.match(r'[.+]##[.+]', nsew):
                    layout[ri][ci] = 'J'
                    added_trace = True
                # F
                elif re.match(r'[.#]\+\+[.#]', nsew) or re.match(r'#[.+][.+]#', nsew):
                    layout[ri][ci] = 'F'
                    added_trace = True
                # 7
                elif re.match(r'[.#]\+[.#]\+', nsew) or re.match(r'#[.+]#[.+]', nsew):
                    layout[ri][ci] = '7'
                    added_trace = True
                # |
                elif re.match(r'\+\+[.#][.#]', nsew) or re.match(r'[.+][.+]##', nsew):
                    layout[ri][ci] = '|'
                    added_trace = True
                # -
                elif re.match(r'[.#][.#]\+\+', nsew) or re.match(r'##[.+][.+]', nsew):
                    layout[ri][ci] = '-'
                    added_trace = True
                    
def get_microseconds(layout):
    print_time = {
            '.':0,
            '#':0,
            '|':2, 
            '-':3,
            'F':5,
            '7':7,
            'L':11,
            'J':13}
    microseconds = 0
    for ri, row in enumerate(layout):
        for ci, loc in enumerate(row):
            microseconds += print_time[loc] * (1 + ri + 1000 * ci)
    return microseconds

if __name__ == '__main__':
    main()
