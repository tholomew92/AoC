import time
import math
from collections import Counter
from heapq import nlargest, nsmallest
from contextlib import contextmanager
from pathlib import Path

HERE = Path(__file__).parent

@contextmanager
def timed(label):
    start = time.perf_counter()
    yield
    print(f"{label}: {time.perf_counter() - start:3f}s")

def first_solution(data: list):
    countdict = {}
    for line in data:
        if not line:
            continue
        val = int(line)
        if val not in countdict:
            countdict[val] = 0
        countdict[val] = countdict[val] + 1
    highest = sorted(countdict, key=countdict.get, reverse=True)[:3]
    lowest = sorted(countdict, key=countdict.get, reverse=False)[:3]
    return math.prod(highest), math.prod(lowest)

def second_solition(d: list):
    counts = Counter(int(line) for line in d if line)
    p1 = math.prod(nlargest(3, counts, key=counts.get))
    p2 = math.prod(nsmallest(3, counts, key=counts.get))

    return p1,p2

def load_data(data = "test.txt"):
    with open(HERE / data) as f:
        return [line.rstrip("\n") for line in f]

with timed("Parsing"):
    data = load_data("input.txt")

with timed("Old solution"):
    old_p1, old_p2 = first_solution(data)
    print(f"Part one: {old_p1}\nPart two: {old_p2}")

with timed("Old solution"):
    new_p1, new_p2 = first_solution(data)
    print(f"Part one: {new_p1}\nPart two: {new_p2}")

assert (old_p1, old_p2) == (new_p1, new_p2), "solutions disagree!"