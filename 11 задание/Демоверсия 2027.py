from math import *
res = 0
for alf in range(1, 1000):
    i = ceil(log2(alf))
    sr = ceil(157 * i / 8)
    if sr * 12_450 <= 955 * 1024:
        res = alf
print(res)
