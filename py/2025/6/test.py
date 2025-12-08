import os
from math import prod

here = os.path.dirname(os.path.abspath(__file__))
inputfilepath = os.path.join(here, "input.txt")
lines = open(inputfilepath).readlines()
total, column, numbers = 0, len(lines[0]) - 2, []
while column >= 0:
    while True:
        numbers.append(int(''.join([line[column] for line in lines[:-1]])))
        if lines[-1][column] == ' ': column -= 1
        else:
            total, numbers, column = total + (sum(numbers) if lines[-1][column] == '+' else prod(numbers)), [], column - 2
            break
print(total)