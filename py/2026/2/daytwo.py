import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2]))
from utils.aoc import timed

HERE = Path(__file__).parent

ORDER = "roygbv"

def load_data(filename = "test.txt"):
    with open(HERE / filename) as f:
        return f.read().split()

def part_one(d: list):
    instructions = d[0]    
    p1 = 0
    prev_waypoint = "r"
    for waypoint in instructions:
        index = ORDER.index(waypoint)
        prev_index = ORDER.index(prev_waypoint)
        if index <= prev_index:
            index += 6
        p1 += (index - prev_index)
        prev_waypoint = waypoint
    return p1

def part_two(d: list):
    instructions = d[0]
    p2 = 0
    prev_waypoint = "r"
    remaining_waypoints = instructions
    while remaining_waypoints:
        prev_ind = ORDER.index(prev_waypoint)
        for steps in reversed(range(6)):
            ind = (prev_ind - (steps + 1)) % 6
            waypoint = ORDER[ind]
            if waypoint in remaining_waypoints:
                p2 += steps + 1
                prev_waypoint = waypoint
                remaining_waypoints = remaining_waypoints.replace(waypoint, "", 1)
                break

    return p2

def part_two_new(d: list):
    instructions = d[0]
    p2 = 0
    prev_waypoint = "r"
    remaining_waypoints = instructions
    while remaining_waypoints:
        prev_ind = ORDER.index(prev_waypoint)
        for steps in reversed(range(6)):
            ind = (prev_ind - (steps + 1)) % 6
            waypoint = ORDER[ind]
            if waypoint in remaining_waypoints:
                prev_waypoint = waypoint
                amount = remaining_waypoints.count(waypoint) - 1
                p2 += ( steps + 1 ) + ( amount * 6 )
                remaining_waypoints = remaining_waypoints.replace(waypoint, "")
                break

    return p2

if __name__ == "__main__":
    with timed("Parsing"):
        data = load_data("input.txt")

    with timed("Part One"):
        print(f"Part One: {part_one(data)}")

    with timed("Part Two"):
        print(f"Part Two: {part_two(data)}")

    with timed("Part Two New"):
        print(f"Part Two New: {part_two_new(data)}")
