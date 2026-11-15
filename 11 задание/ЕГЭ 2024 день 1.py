from math import *
res = 0
for alf in range(1, 1000):
    i = ceil(log2(alf))
    sr = ceil(261 * i / 8)
    if 252500 * sr > 31 * 1024 * 1024:
        res = alf
        break # если просят минимальное число
print(res)
# 9 - answ