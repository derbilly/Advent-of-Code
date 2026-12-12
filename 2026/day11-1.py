#!/usr/bin/env python
import sys

def main():
    acc = 2026

    for instruction in sys.stdin.read().splitlines():
        print(f"acc:{acc}    inst:{instruction}")
        acc = evaluate_instruction(acc, instruction)
    print(f"Item location is {acc}")

def evaluate_instruction(acc, instruction):
    instruction = instruction[6:]
    if ' if ' in instruction:
        instruction, conditional = instruction.split(' if ')
        if not evaluate_conditional(acc, conditional):
            return acc
    return execute_instruction(acc, instruction)

def execute_instruction(acc, instruction):
    if 'acc + ' in instruction:
        val = int(instruction.split()[2])
        return acc + val
    elif ' - acc' in instruction:
        val = int(instruction.split()[0])
        return val - acc
    return 0

def evaluate_conditional(acc, conditional):
    val = int(conditional.split()[2])
    if ' < ' in conditional:
        return acc < val
    elif ' > ' in conditional:
        return acc > val
    print('Uh oh!')
    return False

if __name__ == '__main__':
    main()

