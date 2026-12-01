#!/usr/bin/env python
import sys
filename = sys.argv[1]

def main():
    safe_count = 0
    with open(filename, 'r') as f:
        for line in f.readlines():
            level_sequence = [int(val) for val in line.strip().split()]
            print("===========================================")
            print(level_sequence)
            if is_safe(level_sequence):
                print("Safe!")
                safe_count += 1
            else:
                print("Unsafe!")
                # waiter = input("continue?")
    print(f"{safe_count} safe sequences")

def is_safe(level_sequence):
    level_steps = [n - p for n, p in zip(level_sequence[1:], level_sequence[:-1])]
    reversed_level_steps = [p - n for n, p in zip(level_sequence[1:], level_sequence[:-1])]
    #reversed_level_steps = [n - p for p, n in zip(level_sequence[:0:-1], level_sequence[-2::-1])]
    # print(level_steps)
    # print(reversed_level_steps)
    return check_steps(level_steps) or check_steps(reversed_level_steps)

def check_steps(level_steps):
    min_step_size = 1
    max_step_size = 3
    dampeners = 1
    print(f"Checking steps: {level_steps}")
    indices = iter(range(len(level_steps)))
    for i in indices:
        if (level_steps[i] < min_step_size) or (level_steps[i] > max_step_size):
            if dampeners > 0:
                dampeners -= 1
                if (i == 0) and (level_steps[1] >= min_step_size) and (level_steps[1] <= max_step_size): # first step is unsafe and 2nd is good >> dampen 1st
                    print("Dampening first level")
                elif i == len(level_steps) - 1: # last step is unsafe >> dampen it
                    print("Fixed last step with dampener!")
                    return True
                elif (sum(level_steps[i:i+2]) >= min_step_size) and (sum(level_steps[i:i+2]) <= max_step_size):
                    print(f"Used dampener at step {i}+")
                    next(indices, None) # fixed with dampener
                elif (sum(level_steps[i-1:i+1]) >= min_step_size) and (sum(level_steps[i-1:i+1]) <= max_step_size):
                    print(f"Used dampener at step {i}-")
                else:
                    print(f"Couldn't fix step {i} with dampener!")
                    return False # couldn't fix it with dampener
            else:
                print("No more dampeners!")
                return False # no more dampeners
        print(f"Passed step {i}")
    print("Finished checking all steps")
    return True

if __name__ == '__main__':
    main()




