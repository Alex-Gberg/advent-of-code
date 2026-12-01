from collections import Counter
from functools import reduce
from builtins import *
import operator

counts = Counter()

while True:
    try:
        counts[input()] += 1
    except EOFError:
        break

print(reduce(operator.mul, [int(x[0]) for x in counts.most_common()[:-3-1:-1]], 1))
