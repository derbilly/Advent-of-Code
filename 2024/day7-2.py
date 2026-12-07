#!/usr/bin/env python
import sys
import itertools

def main():
    valid_test_values = []
    for line in sys.stdin.read().splitlines():
        test_value, operands = line.split(": ")
        test_value = int(test_value)
        operands = [int(operand) for operand in operands.split(" ")]
        if test_value_valid(test_value, operands):
            valid_test_values.append(test_value)
    print(sum(valid_test_values))

def test_value_valid(test_value, operands):
    op_sets = itertools.product(['+','*','||'], repeat = len(operands) - 1)
    for op_set in op_sets:
        if compute_value(operands, op_set) == test_value:
            return True
    return False

def compute_value(operands, op_set):
    result = operands[0]
    for n, op in enumerate(op_set):
        if op == '+':
            result += operands[n + 1]
        elif op == '*':
            result *= operands[n + 1]
        elif op == '||':
            result = int(str(result) + str(operands[n + 1]))
    return result

if __name__ == "__main__":
    main()
