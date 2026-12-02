import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2]))
from utils.aoc import timed

HERE = Path(__file__).parent

def load_data(filename = "test.txt"):
    with open(HERE / filename) as f:
        return f.read().split()

def part_one(instructions: list):
    inst_dict = {0: 0, 1: 0, 2: 0, 3:0} # 0 for North, 1 for East, 2 for South, 3 for West
    direction = 0 # North is the initial starting position
    for instruction in instructions:
        direction = (direction + (-1 if instruction[0] == 'L' else 1)) % 4
        steps = int(instruction.rstrip(',')[1:])
        inst_dict[direction] += steps

    return abs((inst_dict[0] - inst_dict[2])) + abs((inst_dict[1] - inst_dict[3]))

def part_two(instructions: list):
    DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    direction = 0 # North is the initial starting position
    visited = set()
    current_position = (0,0)
    for instruction in instructions:
        direction = (direction + (-1 if instruction[0] == 'L' else 1)) % 4
        steps = int(instruction.rstrip(',')[1:])
        
        dx, dy = DIRECTIONS[direction]
        for _ in range(steps):
            x, y = current_position
            x += dx
            y += dy               
            current_position = (x, y)
            if current_position in visited:
                return abs(y) + abs(x)
            visited.add(current_position)
        
    return None

if __name__ == "__main__":
    with timed("Parsing"):
        data = load_data("input.txt")

    with timed("Part One"):
        print(f"Part One: {part_one(data)}")

    with timed("Part Two"):
        print(f"Part Two: {part_two(data)}")
    