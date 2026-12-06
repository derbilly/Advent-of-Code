#!/usr/bin/env python
import sys

target_rows = {1:47, 2:29, 3:56}
target_cols = {1:30, 2:59, 3:35}

def main():
    nodes_list, links = get_puzzle_input()
    airfield = Airfield()
    nodes = {nodename:Node(nodename, airfield) for nodename in nodes_list}
    print("Manual" + '-'*34)
    for node in nodes.values():
        for link in get_connections(node.name, links):
            node.add_link(nodes[link])
        print(node)
    print('-'*40)

    # build map row by row
    row = 0
    col = 0
    # start with corner 2 links
    for node in nodes.values():
        if not node.placed and len(node.links) == 2:
            node.place(row, col)
            break
    # place first row
    node = None
    # find any corner node
    while True:
        node = airfield.grid[row][col].find_next()
        col += 1
        node.place(row, col)
        if len(node.links) == 2:
            break
    # place other rows
    while airfield.grid[row][col].get_free_links() > 0:
        row += 1
        for col in range(len(airfield.grid[row - 1])):
            node = airfield.grid[row - 1][col].find_next()
            node.place(row, col)
    print(airfield) 
    print(f"The middle light ID is {airfield.get_middle()}")
    print(f"grid size is {len(airfield.grid)}X{len(airfield.grid[0])}")
    rows = dict()
    cols = dict()
    
    for n in [1, 2, 3, 2026]:
        rows[n], cols[n] = airfield.get_coordinates(str(n))
    # transform_values(rows, cols)
    rows, cols = transform(rows, cols)
    print(f"location of 2026 is ({rows[2026]}, {cols[2026]})")

def check_relative_positions(rows, cols):
    checks = []
    for n, m in [(1, 2), (1, 3), (2, 3)]:
        print(f"Checking {n}->{m} TARGET: ({target_rows[n] - target_rows[m]},{target_cols[n] - target_cols[m]}) ACTUAL:  ({rows[n] - rows[m]},{cols[n] - cols[m]})")
        checks.append(rows[n] - rows[m] == target_rows[n] - target_rows[m])
        checks.append(cols[n] - cols[m] == target_cols[n] - target_cols[m])
    print(all(checks))
    return all(checks)

def transform(rows, cols):
    # check rotation, flipping
    if check_relative_positions(rows, cols): # x y
        pass
    elif check_relative_positions(rows, {n:-col for n, col in cols.items()}): # x -y
        cols = {n:-col for n, col in cols.items()}
    elif check_relative_positions({n:-row for n, row in rows.items()}, cols): # -x y
        rows = {n:-row for n, row in rows.items()}
    elif check_relative_positions({n:-row for n, row in rows.items()}, {n:-col for n, col in cols.items()}): # -x -y
        rows = {n:-row for n, row in rows.items()}
        cols = {n:-col for n, col in cols.items()}
    elif check_relative_positions(cols, rows): # y x
        rows, cols = cols, rows
    elif check_relative_positions({n:-col for n, col in cols.items()}, rows): # -y x
        rows, cols = {n:-col for n, col in cols.items()}, rows
    elif check_relative_positions(cols, {n:-row for n, row in rows.items()}): # y -x
        rows, cols = cols, {n:-row for n, row in rows.items()}
    elif check_relative_positions({n:-col for n, col in cols.items()}, {n:-row for n, row in rows.items()}): # -y -x
        rows, cols = {n:-col for n, col in cols.items()}, {n:-row for n, row in rows.items()}
    # translate
    row_adj = target_rows[1] - rows[1]
    col_adj = target_cols[1] - cols[1]
    rows = {n:row + row_adj for n, row in rows.items()}
    cols = {n:col + col_adj for n, col in cols.items()}
    return rows, cols

class Node():
    def __init__(self, name, airfield):
        self.name = name
        self.links = []
        self.airfield = airfield
        self.placed = False
        
    def __str__(self):
        return f"{self.name} ({self.airfield.get_coordinates(self.name)}): {','.join([link.name for link in self.links])}" 

    def add_link(self, node):
        self.links.append(node)

    def place(self, row, col):
        self.airfield.add_node(self, row, col)
        self.placed = True

    def find_next(self):
        candidates = []
        num_free_links = []
        for node in self.links:
            free_links = 0
            if node.placed:
                continue
            for link in node.links:
                if link != self and not link.placed:
                    free_links += 1
            candidates.append(node)
            num_free_links.append(free_links)
        if len(candidates) == 0:
            return None
        return candidates[num_free_links.index(min(num_free_links))]

    def get_free_links(self):
        num_free_links = 0
        for node in self.links:
            if not node.placed:
                num_free_links += 1
        return num_free_links

class Airfield():
    def __init__(self):
        self.grid = []
        self.origin_row = 0
        self.origin_col = 0

    def add_node(self, node, ri, ci):
        current_cols = max((len(r) for r in self.grid), default=0)
        target_cols = max(ci + 1, current_cols)
        target_rows = max(ri + 1, len(self.grid))
        for row in self.grid:
            if len(row) < target_cols:
                row.extend([None] * (target_cols - len(row)))
        while len(self.grid) < target_rows:
            self.grid.append([None] * target_cols)
        self.grid[ri][ci] = node

    def __str__(self):
        return '\n'.join([''.join([f"{c.name:5s}" for c in r]) for r in self.grid])

    def get_middle(self):
        cols = len(self.grid[0])
        rows = len(self.grid)
        return self.grid[rows//2][cols//2].name

    def get_coordinates(self, name):
        for ri, row in enumerate(self.grid):
            for ci, node in enumerate(row):
                if node.name == name:
                    return ri + self.origin_row, ci + self.origin_col

def get_puzzle_input():
    links = list()
    nodes = set()
    for line in sys.stdin.read().splitlines():
        node, other_nodes = line.split('-')
        nodes.add(node)
        other_nodes = other_nodes.split(',')
        for other_node in other_nodes:
            nodes.add(other_node)
            links.append([node, other_node])
    return nodes, links

def get_connections(node, links):
    return [connected for link in links if node in link
            for connected in link if connected != node]

if __name__ == "__main__":
    main()

