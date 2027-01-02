from fractions import Fraction as F
from itertools import combinations, product
from math import cos, pi

edges = list(combinations(range(4), 2))
for p in (2, 3, 5, 7, 11, 13):
    d = p**3
    g = 1-cos(2*pi/p)
    K = 16*p**8/g
    M = 8*d*p*p/g
    assert max(2+d*M, 2+6*d*p*p, d*(2+8*d)) <= K
    assert (1+16*K)*2**(-21)/K**2 <= 1/(65536*K)
    if p > 3:
        continue
    for light in (False, True):
        def z(b):
            return d*int(not any(b)) if light else 1
        B = list(product(range(p), repeat=6))
        assert sum(map(z, B)) == (d if light else d*d)
        for t in range(4):
            star = [k for k, edge in enumerate(edges) if t in edge]
            U = [b for b in B if all(not b[k]
                 for k in range(6) if k not in star)]
            for q in product(range(p), repeat=3):
                def phase(b):
                    n = sum(b[k]*v for k, v in zip(star, q))
                    return cos(2*pi*n/p)
                s = sum(z(b)*phase(b) for b in U)/d
                assert abs(s-int(light or not any(q))) < 1e-10
c = F(1)
for i in range(4):
    assert c < 16 and c/32768 < F(1, 100)
    c = 2*c+4*c*c/32768
assert 15*4*16**2 <= 16384
print("budgets and both arrays OK")
