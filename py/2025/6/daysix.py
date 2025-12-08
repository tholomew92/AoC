import os
import time
import math

start_time = time.time()

here = os.path.dirname(os.path.abspath(__file__))
testfilepath = os.path.join(here, "test.txt")
testfile = open(testfilepath, "r")
inputfilepath = os.path.join(here, "input.txt")
inputfile = open(inputfilepath, "r")

p1 = p2 = 0

data = inputfile.readlines()
vallist = []

operators = data.pop().rstrip().split(' ')
operators = list(filter(None, operators))



for line in data:
    rowval = line.rstrip().split(' ')
    rowval = list(filter(None, rowval))
    colind = 0
    for val in rowval:
        if len(vallist) == colind:
            vallist.append([])
        vallist[colind].append(int(val))
        colind += 1


breakind = []

for i in range(len(data[0])):
    if all(val[i] == ' ' for val in data):
        breakind.append(i)


p2vals = []

for line in data:
    rowval = line.rstrip('\n')
    colind = 0
    prev = 0
    for ind in breakind:
        if len(p2vals) == colind:
            p2vals.append([])
        p2vals[colind].append(rowval[prev:ind])
        prev = ind
        colind += 1
    if len(p2vals) == colind:
        p2vals.append([])
    p2vals[colind].append(rowval[prev:])

parsedp2 = []
for vals in p2vals:
    parsedp2.append([])
    for i in range(len(str(vals[0]))):
        parsedp2[-1].append('')
        for val in vals:
            parsedp2[-1][i] += val[i]

for i in range(len(operators)):
    if operators[i] == '*':
        p1 += math.prod(vallist[i])
        tval = 1
        for val in parsedp2[i]:
            if val.strip():
                tval *= int(val)
        p2 += tval
    else:
        p1 += sum(vallist[i])
        tval = 0
        for val in parsedp2[i]:
            if val.strip():
                tval += int(val)
        p2 += tval

end_time = time.time() - start_time

print(f"Part one: {p1}")
print(f"Part two: {p2}")
print(f"Time taken: {end_time:3f} s")