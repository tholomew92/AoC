import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2]))
from utils.aoc import timed

HERE = Path(__file__).parent

KEYPAD_PART_ONE = {
    (-1, -1): "1", (0, -1): "2", (1, -1): "3",
    (-1, 0): "4", (0, 0): "5", (1, 0): "6",
    (-1, 1): "7", (0, 1): "8", (1, 1): "9"
}

KEYPAD_PART_TWO = {
    (0, -2): "1",
    (-1, -1): "2", (0, -1): "3", (1, -1): "4",
    (-2, 0): "5", (-1, 0): "6", (0, 0): "7", (1, 0): "8", (2, 0): "9",
    (-1, 1): "A", (0, 1): "B", (1, 1): "C",
    (0, 2): "D"
}

DIRECTIONS = {
    "L": (-1, 0), 
    "R": (1, 0), 
    "U": (0, -1), 
    "D": (0, 1)
}

def load_data(filename = "test.txt"):
    with open(HERE / filename) as f:
        return f.read().split()

def part_one(d: list):
    pos = (0, 0)
    p1 = ""
    for row in d:
        for step in row:
            x, y = pos
            dx, dy = DIRECTIONS[step]
            x += dx
            y += dy
            if (x, y) in KEYPAD_PART_ONE:
                pos = (x, y)
        p1 += KEYPAD_PART_ONE[pos]
        
    return p1

def part_one_clamp(d: list):
    pos = (0, 0)
    p1 = ""
    for row in d:
        for step in row:
            x, y = pos
            dx, dy = DIRECTIONS[step]
            x = max(-1, min(1, x + dx))
            y = max(-1, min(1, y + dy))
            pos = (x, y)
        p1 += KEYPAD_PART_ONE[pos]
        
    return p1

def part_two(d: list):
    pos = (-2, 0)
    p2 = ""

    for row in d:
        for step in row:
            x, y = pos
            dx, dy = DIRECTIONS[step]
            x += dx
            y += dy
            if (x, y) in KEYPAD_PART_TWO:
                pos = (x, y)
        p2 += KEYPAD_PART_TWO[pos]

    return p2

if __name__ == "__main__":
    with timed("Parsing"):
        data = load_data("input.txt")

    with timed("Part One no clamp"):
        print(part_one(data))
        
    with timed("Part One clamp"):
        print(part_one_clamp(data))
                
    with timed("Part Two"):
        print(part_two(data))