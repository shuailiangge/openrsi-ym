# Python 3, standard library. Run without -O.
from fractions import Fraction as F
from itertools import combinations, product
if not __debug__:
    raise SystemExit("assertions required")
edges = list(combinations(range(4), 2))
pairs = [(0,5), (1,4), (2,3)]
def bit(x,i):
    return (x >> i) & 1
def sign(x):
    return (-1)**bin(x).count("1")
def split(t,B):
    e=m=0
    for i,(j,k) in enumerate(pairs):
        if t not in edges[j]:
            j,k=k,j
        e += bit(B,j) << i
        m += bit(B,k) << i
    return e,m
def row(t,m,q):
    return [sign(e&q) if n==m else 0
            for e,n in (split(t,B) for B in range(64))]
for s in range(8):
    h=[sign(s&e&m) for e,m in (split(0,B) for B in range(64))]
    for t,m,q in product(range(4),range(8),range(8)):
        assert sum(a*b for a,b in zip(h,row(t,m,q)))==8*(q==(m&s))
# Independent dimension check: star values fixed, Fourier
# coefficients with q outside m vanish. Homogeneous rank.
basis={}
def add(v):
    v=list(map(F,v))
    for i in range(64):
        a=v[i]
        if not a:
            continue
        if i not in basis:
            basis[i]=[b/a for b in v]
            return
        v=[b-a*c for b,c in zip(v,basis[i])]
for t,m,q in product(range(4),range(8),range(8)):
    if m==0 or q & ~m:
        add(row(t,m,q))
assert len(basis)==57
# Walls in units of initial defect. Square the log bound.
d=F(1,32768)
a=F(1)
for k in range(4):
    assert a<=16 and a*d<F(1,100)
    b=4*a*a
    a=2*a+b*d
assert 15*4*16**2<=16384
assert 2+28*(1+2*d)<=32
assert (1-32*d)/(1+32*d)>=1-64*d>96*d
# Negative control: retain the neutral sector only in cut 0.
h=[int(split(0,B)[1]==0) for B in range(64)]
assert sum(a*b for a,b in zip(h,row(1,0,0)))==2
print("2048 coefficients OK, rank 57, bounds and control OK")
