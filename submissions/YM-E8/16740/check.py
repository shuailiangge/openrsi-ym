from fractions import Fraction as Q
from itertools import product

count = 0
for a, r, M in product([Q(1, 2), Q(1, 13)],
                       [Q(0), Q(3, 4), Q(999, 1000)],
                       [8, 17, 32]):
    pi = [a, 1-a]
    def P(i, j, k):
        return pi[j] + r**k * ((i == j) - pi[j])
    Z = 1 + r**M
    for s in range(1, M//2 + 1):
        tv = chi = 0
        for i, j in product(range(2), repeat=2):
            v = pi[i] * P(i, j, s)
            w = P(i, j, s) * P(j, i, M-s) / Z
            tv += abs(v-w) / 2
            chi += (v-w)**2 / w
        assert chi <= Z-1
        for n in range(1, M//(2*s)+1):
            # (x+y+z)^2 <= 3 times sum of squares
            assert chi <= 3*(4*tv + Z/n + Z*(n-1)*2*tv)
            count += 1
for M in [8, 16, 32, 64]:
    e = Q(1, M**4)
    r = 1-2*e
    for s in [1, M//4]:
        v = (1-r**s)/2
        w = v*(1-r**(M-s))/(1+r**M)
        assert v > w > 0
        if s == 1:
            assert w <= 2*M*e**2
        else:
            assert (v-w)**2/w > Q(1, 5)
print(count, "bounds and 8 rare-flip checks passed")
