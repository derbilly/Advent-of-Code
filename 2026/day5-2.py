#!/usr/bin/env python
import sys

def main():
    buttons = get_puzzle_input()
    print(f"Buttons: {buttons}")
    max_digits = 4
    possible_values = {0}
    new_values_added = True

    while new_values_added:
        new_values_added = False
        for value in tuple(possible_values):
            for button in buttons:
                new_value = press_button(value, button)
                if len(str(new_value)) <= max_digits and new_value not in possible_values:
                    possible_values.add(press_button(value, button))
                    new_values_added = True
                    # print(f"[{button}] {possible_values}")
    print(f"Sum of possible values is {sum(possible_values)}")

def press_button(value, button):
    if button == "oct":
        return int(oct(value)[2:])
    elif button == "bksp":
        return value // 10
    elif button[0] == '*':
        return value * int(button[1:])
    elif button[0] == '/':
        return value // int(button[1:])
    elif '->' in button:
        a, b = button.split('->')
        return int(str(value).replace(a, b))
    else:
        return value * 10 + int(button)

def get_puzzle_input():
    return [x[1:-1] for x in sys.stdin.read().strip().split(' ')]

if __name__ == "__main__":
    main()
