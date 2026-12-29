from fractions import Fraction as F
from itertools import product

bits = list(product(range(2), repeat=3))
def sign(q, e):
    return (-1)**sum(x*y for x, y in zip(q, e))

for q in bits:
    for j in range(3):
        u = tuple(int(k == j) for k in range(3))
        coeff = F(1 + sign(q, u), 8)
        assert coeff == F(int(q[j] == 0), 4)
    for m in bits:
        assert sum(sign(q,e)*sign(m,e) for e in bits) == 8*(m == q)
for e in bits:
    row = [sum(sign(q,e) for q in bits if sum(q)==k)
           for k in range(4)]
    assert row == [[1,3,3,1], [1,1,-1,-1],
                   [1,-1,-1,1], [1,-3,3,-1]][sum(e)]
    assert 1 + F(1,2)*sign((1,1,1), e) > 0

h = F(1,32768)
a = 1
for k in range(4):
    assert a <= 16 and a*h <= F(1,100)
    a = 2*a + 4*a*a*h
assert 15*4*16**2 <= 16384
assert 1-32*h-(1+2*h)/3 > F(1,2)
assert (1-98*h)/(1+2*h) >= 1-100*h
assert 102 <= 16384 and 1-100*h > 102*h
assert (1-224*h)/(1+226*h) > F(1,2) > 800*h
assert 8*(1-100*h)/(1+2*h)-(1+226*h) > 4*(1+146*h)
print("Projection, signs and bounds passed.")
