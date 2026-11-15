from math import *
res = 0
for x in range(1, 1000):
    alf = 10 + 26 + 450
    i = ceil(log2(alf))
    sr = ceil(x * i / 8)
    if 708 * sr > 213 * 1024:
        res = x
        break
print(res)