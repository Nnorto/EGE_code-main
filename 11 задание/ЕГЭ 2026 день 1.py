from math import *
res = 0
for alf in range(1, 10000):
    i = ceil(log2(alf))
    sr = ceil(172 * i / 8)
    if 187_564 * sr <= 39 * 1024 * 1024:
        res = alf
print(res)