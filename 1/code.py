from collections import defaultdict
from functools import reduce
from math import prod
numbers = []

count = defaultdict(int)

with open("input", 'r') as file:
    for strnum in file:
        n = int(strnum)
        count[n] = count[n] + 1

# print(numbers[:10])
# print(count)

# reverse to do part 2
topthree = sorted(list(count.items()),key=lambda x: x[1], reverse=True)[:3]

print(prod([n[0] for n in topthree]))
