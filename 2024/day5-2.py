#!/usr/bin/env python
import sys

def main():
    rules, updates = process_input()
    # print_rules(rules)
    # print_updates(updates)
    rules = sort_rules(rules)
    print_rules(rules)

    middle_pages_sum = 0
    fixed_middle_pages_sum = 0
    for update in updates:
        print(update)
        update_valid = True
        for rule in rules:
            if rule_violated(update, rule):
                update_valid = False
                print(f"Rule {rule} violated!")
                ordered = fix_order(update, rules)
                print(f"old order: {update}")
                print(f"new order: {ordered}")
                print(f"fixed sum {fixed_middle_pages_sum} + {ordered[len(ordered)//2]}")
                fixed_middle_pages_sum += ordered[len(ordered)//2]
                break
        if update_valid:
            middle_pages_sum += update[len(update)//2]
    print(f"Middle pages sum: {middle_pages_sum}")
    print(f"Fixed middle pages sum: {fixed_middle_pages_sum}")

def rule_violated(update, rule):
    try:
        last_preceding = len(update) - 1 - update[::-1].index(rule[0])
        first_succeeding = update.index(rule[1])
        return last_preceding > first_succeeding
    except ValueError:
        return False

def process_input():
    rules = []
    updates = []
    for line in sys.stdin:
        line = line.rstrip()
        if line == '':
            break
        rules.append(tuple(int(x) for x in line.split('|')))
    for line in sys.stdin:
        line = line.rstrip()
        updates.append(tuple(int(x) for x in line.split(',')))
    return rules, updates

def print_rules(rules):
    print("RULES:")
    for rule in rules:
        print(rule)

def print_updates(updates):
    print("UPDATES:")
    for update in updates:
        print(f"{len(update)}: {update}")

def sort_rules(rules):
    return sorted(rules)

def fix_order(update, rules):
    print(update)
    ordered = list(update)
    finished = False
    while not finished:
        finished = True
        for rule in rules:
            try:
                i1 = ordered.index(rule[0])
                i2 = ordered.index(rule[1])
                if i1 > i2:
                    ordered[i1], ordered[i2] = ordered[i2], ordered[i1]
                    finished = False
            except ValueError:
                pass
    return ordered
            





if __name__ == "__main__":
    main()
