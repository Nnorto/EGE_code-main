from math import *
res = 0
for x in range(1, 1000):
    alf = 10 + 52 + 963
    i = ceil(log2(alf))
    sr = ceil(x * i / 8)
    if sr * 2000 <= 693 * 1024:
        res = x
print(res)
# 257 - answ