from math import *
res = 0
for alf in range(1, 1000):
    i = ceil(log2(alf))
    sr = ceil(440 * i / 8)
    if 1_892_412 * sr >= 305_726 * 1024:
        res = alf
        break
print(res)
