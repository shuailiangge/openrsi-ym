from fractions import Fraction as F
from itertools import product

# Flip sign i, refresh coordinate j, stationary mass p at j=0.
states = list(product((-1, 1), (0, 1)))
p = F(1, 5)
def pi(x):
    return (p if x[1] == 0 else 1-p)/2

def K(n, x, y):
    w = 2*pi(y)
    return ((1 + x[0]*y[0]*r**n) *
            (1 + b**n*((x[1] == y[1])/w - 1)))

def Z(n):
    return (1+r**n)*(1+b**n)

for r, b in product((F(1,3), F(99,100), F(99999,100000)),
                    (F(1,4), F(3,4))):
    for M, s in ((12,0), (20,1), (32,8), (120,3)):
        t, h, k = M-s, 2, max(s, 3)
        assert b**k <= F(1,2) and Z(h) <= 2*(1+b**h)
        mass = tv = diff = 0
        for x, y in product(states, repeat=2):
            a = pi(x)*pi(y)*K(s,x,y)
            c = a*K(t,x,y)/Z(M)
            mass += c
            tv += abs(c-a)/2
            if x[0] != y[0]:
                diff += c
        assert mass == 1
        assert diff == (1-r**s)*(1-r**t)/(2*(1+r**M))
        bound = (5*(Z(t)-Z(t+k))+b**k*Z(t))/Z(M)
        assert tv <= bound <= 2*(1+b**h)*(F(5*k,t-h)+b**k)
print("24 exact slab comparisons passed.")
