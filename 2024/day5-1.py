#!/usr/bin/env python
import sys

def main():
    rules, updates = process_input()
    #print_rules(rules)
    #print_updates(updates)

    middle_pages_sum = 0
    for update in updates:
        print(update)
        update_valid = True
        for rule in rules:
            if rule_violated(update, rule):
                update_valid = False
                print(f"Rule {rule} violated!")
                break
        if update_valid:
            middle_pages_sum += update[len(update)//2]
    print(f"Middle pages sum: {middle_pages_sum}")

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

if __name__ == "__main__":
    main()
