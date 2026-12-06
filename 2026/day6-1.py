#!/usr/bin/env python
import sys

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

class Node():
    def __init__(self, name, airfield):
        self.name = name
        self.links = []
        self.airfield = airfield
        self.row = None
        self.col = None
        self.placed = False
        
    def __str__(self):
        return f"{self.name} ({self.row}, {self.col}): {','.join([link.name for link in self.links])}" 

    def add_link(self, node):
        self.links.append(node)

    def place(self, row, col):
        self.row = row
        self.col = col
        self.airfield.add_node(self)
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

    def add_node(self, node):
        current_cols = max((len(r) for r in self.grid), default=0)
        target_cols = max(node.col + 1, current_cols)
        target_rows = max(node.row + 1, len(self.grid))
        for row in self.grid:
            if len(row) < target_cols:
                row.extend([None] * (target_cols - len(row)))
        while len(self.grid) < target_rows:
            self.grid.append([None] * target_cols)
        self.grid[node.row][node.col] = node

    def __str__(self):
        return '\n'.join(['\t'.join([c.name for c in r]) for r in self.grid])

    def get_middle(self):
        cols = len(self.grid[0])
        rows = len(self.grid)
        return self.grid[rows//2][cols//2].name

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

