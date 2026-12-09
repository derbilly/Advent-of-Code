#!/usr/bin/env python
import sys
import re
from time import sleep

def main():
    layout = get_puzzle_input()
    show_layout(layout)
    deduce_traces(layout)
    show_layout(layout)
    print_time = get_microseconds(layout)
    print(f"The partially repaired board will take {print_time} microseconds to print.")
    repaired_layout = guess_layout(layout)
    print("final layout")
    show_layout(layout)
    print("returned layout")
    show_layout(repaired_layout)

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

# need to check for conflicts and return False if conflict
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
                # check for conflicts
                if nsew.count('+') > 2 or nsew.count('#') > 2:
                    return False
                # L
                elif re.match(r'\+[.#]\+[.#]', nsew) or re.match(r'[.+]#[.+]#', nsew):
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
    return True # no conflicts
                    
def find_next_unrepaired_location(layout):
    # find the next unrepaired position
    for ri, row in enumerate(layout):
        for ci, loc in enumerate(row):
            if loc == '.':
                print(f"found an unrepaired location at {ri},{ci}!")
                return ri, ci

def guess_layout(layout):
    while [loc for row in layout for loc in row].count('.') > 0:
        ri, ci = find_next_unrepaired_location(layout)
        candidates = get_candidates(layout, ri, ci)
        deduce_success = False
        for candidate in candidates:
            tentative = layout.copy()
            tentative[ri][ci] = candidate
            if [loc for row in tentative for loc in row].count('.') > 0 and is_looped(tentative, ri, ci):
                print("bad loop")
                continue
            if deduce_traces(tentative):
                deduce_success = True
                break
        if deduce_success:
            layout = tentative
            print("found a guess that worked without creating a sub loop!")
            show_layout(layout)
        else:
            print("layout failed!")
            return tentative
    print("guess failure!")

def is_looped(layout, ri, ci):
    r0, c0 = ri, ci
    loc = layout[ri][ci]
    if loc in '|LJ':
        from_dir = 'n'
    elif loc in '-7':
        from_dir = 'w'
    elif loc == 'F':
        from_dir = 'e'
    print(f"{from_dir}> {ri},{ci}")
    while True:
        sleep(0.2)
        loc = layout[ri][ci]
        if loc == '.':
            return False
        if from_dir == 'n':
            if loc == '|':
                from_dir = 'n'
                ri += 1
            elif loc == 'L':
                from_dir = 'w'
                ci += 1
            elif loc == 'J':
                from_dir = 'e'
                ci -= 1
        elif from_dir == 's':
            if loc == '|':
                from_dir = 's'
                ri -= 1
            elif loc == '7':
                from_dir = 'e'
                ci -= 1
            elif loc == 'F':
                from_dir = 'w'
                ci += 1
        elif from_dir == 'e':
            if loc == '-':
                from_dir = 'e'
                ci -= 1
            elif loc == 'F':
                from_dir = 'n'
                ri += 1
            elif loc == 'L':
                from_dir = 's'
                ri -= 1
        elif from_dir == 'w':
            if loc == '-':
                from_dir = 'w'
                ci += 1
            elif loc == '7':
                from_dir = 'n'
                ri += 1
            elif loc == 'J':
                from_dir = 's'
                ri -= 1
        print(f"{from_dir}> {ri},{ci}")
        if ri == r0 and ci == c0:
            print("looped")
            return True
        


        


def get_candidates(layout, ri, ci):            
    length = len(layout)
    width = len(layout[0])
    candidates = []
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
    nsew = ''.join([north, south, east, west])
    # find candidates
    # F
    if re.match(r'[^+][^#][^#][^+]', nsew):
        candidates.append('F')
    # 7
    if re.match(r'[^+][^#][^+][^#]', nsew):
        candidates.append('7')
    # J
    if re.match(r'[^#][^+][^+][^#]', nsew):
        candidates.append('J')
    # L
    if re.match(r'[^#][^+][^#][^+]', nsew):
        candidates.append('L')
    # |
    if re.match(r'[^#][^#][^+][^+]', nsew):
        candidates.append('|')
    # -
    if re.match(r'[^+][^+][^#][^#]', nsew):
        candidates.append('-')
    print(f"candidate matches are {candidates}")
    return candidates
    

    # find possible matches
    # copy layout
    # guess match, deduce from there and check if no conflicts
    # if conflict, try next match
    # no conflicts tentative_layout > layout
    # move on to next remaining unrepaired site and repeat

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
