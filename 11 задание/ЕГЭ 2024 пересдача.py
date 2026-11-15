from math import *
res = 0
for x in range(1, 1000):
    i = ceil(log2(10 + 26 + 450))
    sr = ceil(x * i / 8)
    if 575 * sr > 100 * 1024:
        res = x
        break # если просят минимальное число
print(res)
# 159 - answ