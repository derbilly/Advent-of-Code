#!/usr/bin/env python
import sys

def main():
    barcodes = get_puzzle_input()
    # display_barcodes(barcodes)
    total_instructions = 0
    for barcode in barcodes:
        # print(barcode)
        total_instructions += get_instructions(barcode)
    print(f"{total_instructions} total instructions")

def get_puzzle_input():
    return [sys.stdin.read().replace('\n', '')]

def display_barcodes(barcodes):
    print('\n'.join(barcodes))

def get_instructions(barcode):
    for num_inst in range(1, len(barcode)):
        # print(f"checking {num_inst} instructions")
        if check_instruction_length(num_inst, barcode):
            return num_inst
    return len(barcode)

def check_instruction_length(num_inst, barcode):
    # repeat through barcode and determine the values until end or a conflict
    guess = ['?'] * num_inst
    for barcode_i in range(len(barcode)):
        # print(f"Guess is '{''.join(guess)}'")
        guess_i = barcode_i % num_inst
        if barcode[barcode_i] == '?':
            continue
        elif guess[guess_i] == barcode[barcode_i]:
            continue
        elif guess[guess_i] == '?':
            guess[guess_i] = barcode[barcode_i]
        else:
            # print(f"'{''.join(guess)}' {num_inst} instructions failed!")
            return False
    # print(f"'{''.join(guess)}' {num_inst} instructions succeeded!")
    return True

if __name__ == "__main__":
    main()


