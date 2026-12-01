import os
import time
import math

start_time = time.perf_counter()

here = os.path.dirname(os.path.abspath(__file__))
testfilepath = os.path.join(here, "test.txt")
testfile = open(testfilepath, "r")
inputfilepath = os.path.join(here, "input.txt")
inputfile = open(inputfilepath, "r")

data = [line.rstrip("\n") for line in inputfile]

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
p1 = math.prod(highest)
p2 = math.prod(lowest)
end_time = time.perf_counter() - start_time

print(f"Part one: {p1}")
print(f"Part two: {p2}")
print(f"Time taken: {end_time:3f} s")