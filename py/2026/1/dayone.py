import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2]))
from utils.aoc import timed

import math
from collections import Counter
from heapq import nlargest, nsmallest

HERE = Path(__file__).parent

def load_data(filename = "test.txt"):
    with open(HERE / filename) as f:
        return f.read().split()

def first_solution(d: list):
    countdict = {}
    for line in d:
        val = int(line)
        if val not in countdict:
            countdict[val] = 0
        countdict[val] = countdict[val] + 1
    highest = sorted(countdict, key=countdict.get, reverse=True)[:3]
    lowest = sorted(countdict, key=countdict.get, reverse=False)[:3]
    return math.prod(highest), math.prod(lowest)

def second_solution(d: list):
    counts = Counter(map(int,d))
    p1 = math.prod(nlargest(3, counts, key=counts.get))
    p2 = math.prod(nsmallest(3, counts, key=counts.get))

    return p1,p2

if __name__ == "__main__":
    with timed("Parsing"):
        data = load_data("input.txt")

    with timed("Old solution"):
        old_p1, old_p2 = first_solution(data)
        print(f"Part one: {old_p1}\nPart two: {old_p2}")

    with timed("New solution"):
        new_p1, new_p2 = second_solution(data)
        print(f"Part one: {new_p1}\nPart two: {new_p2}")

    assert (old_p1, old_p2) == (new_p1, new_p2), "solutions disagree!"