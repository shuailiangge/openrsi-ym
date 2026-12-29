"""Consistency checks for Sections 3 and 10 (NumPy). They do not test the Lean input.
1) K = (pi^2|x|^4)^(-1) Lambda^2 I is invertible and the free two-point matrix of the 21 labels q_PQ has rank 21;
2) <C_P,C_Q>/(h^4 <F_P,F_Q>), 2 S_P/(h^4 <F_P,F_P>), Q/(h^4 u_0) -> 1 on the links of rescaled random radial jets;
3) covariance of <C_P,C_Q>, S_P and Q under signed permutations of random configurations."""
import itertools as it, math
import numpy as np
rng = np.random.default_rng(20261226); E = np.eye(4, dtype=int); H = lambda M: M.conj().T
planes = list(it.combinations(range(4), 2))
x = np.ones(4); I = np.eye(4)-2*np.outer(x, x)/(x@x)
L2 = np.array([[I[a, c]*I[b, d]-I[a, d]*I[b, c] for c, d in planes] for a, b in planes])
lab = list(it.combinations_with_replacement(range(6), 2))
M = np.array([[L2[p, r]*L2[q, s]+L2[p, s]*L2[q, r] for r, s in lab] for p, q in lab])
assert np.allclose(L2@L2.T, np.eye(6)) and np.linalg.matrix_rank(M) == 21; print("1) rank", np.linalg.matrix_rank(M))
pr = lambda X, Y: -np.trace(X@Y).real/len(X)

def basis(m):
    B = []
    for a, b in it.combinations(range(m), 2):
        for z, w in ((1, -1), (1j, 1j)):
            X = np.zeros((m, m), complex); X[a, b] = z; X[b, a] = w; B.append(X)
    for a in range(1, m):
        B.append(np.diag([1j]*a+[-1j*a]+[0]*(m-a-1)))
    return np.array([X/math.sqrt(pr(X, X)) for X in B])

def expm(A):                                       # A is anti-Hermitian
    w, V = np.linalg.eigh(-1j*A); return (V*np.exp(1j*w))@H(V)

def link(A, h, x, i, n=8):                         # parallel transport along a link, fourth-order Magnus steps
    d, s, u = 1/n, math.sqrt(3), 1
    for k in range(n):
        a, b = (h*A(i, h*(x+(k+0.5+c*s/6)*d*E[i])) for c in (-1, 1))
        u = u@expm(d*(a+b)/2+s/12*d*d*(a@b-b@a)) if k else expm(d*(a+b)/2+s/12*d*d*(a@b-b@a))
    return u

def leaves(g, i, j):                               # the four plaquettes at 0, based at 0 and turning from i to j
    o, a, b = 0*E[0], E[i], E[j]
    return [g(o, i)@g(a, j)@H(g(b, i))@H(g(o, j)), g(o, j)@H(g(b-a, i))@H(g(-a, j))@g(-a, i),
            H(g(-a, i))@H(g(-a-b, j))@g(-a-b, i)@g(-b, j), H(g(-b, j))@g(-b, i)@g(a-b, j)@H(g(o, i))]
C = lambda g, P: sum(U-H(U) for U in leaves(g, *P))/8
S = lambda g, P: sum(1-np.trace(U).real/len(U) for U in leaves(g, *P))/4
trip = ((1, (0, 1), (2, 3)), (-1, (0, 2), (1, 3)), (1, (0, 3), (1, 2)))
charge = lambda F: sum(s*pr(F(P), F(Q)) for s, P, Q in trip)/3

def cached(f):
    d = {}
    def g(x, k):
        key = (*map(int, x), k)
        if key not in d: d[key] = f(x, k)
        return d[key]
    return g

for m in (2, 3):
    T = basis(m); c = rng.normal(size=(4, 4, len(T))); c -= c.swapaxes(0, 1)
    d = rng.normal(size=(4, 4, 4, len(T))); d -= d.swapaxes(0, 1)
    A = lambda i, x: np.tensordot(0.5*np.einsum('ka,k->a', c[:, i], x)+np.einsum('kla,k,l->a', d[:, i], x, x), T, 1)
    F = lambda P: np.tensordot(c[P], T, 1)
    for h in (0.1, 0.05, 0.025):
        g = cached(lambda x, k: link(A, h, x, k)); r = [charge(lambda P: C(g, P))/h**4/charge(F)]
        r += [2*S(g, P)/h**4/pr(F(P), F(P)) for P in planes]
        r += [pr(C(g, P), C(g, Q))/h**4/pr(F(P), F(Q)) for P, Q in it.combinations(planes, 2)]
        print("2) SU(%d) h=%.3f  Q: %.5f  largest |ratio-1|: %.1e" % (m, h, r[0], max(abs(np.array(r)-1))))
    assert max(abs(np.array(r)-1)) < 0.05
    def haar(x, k):
        q, t = np.linalg.qr(rng.normal(size=(m, m))+1j*rng.normal(size=(m, m)))
        q = q*(np.diag(t)/abs(np.diag(t))); return q/np.linalg.det(q)**(1/m)
    U = cached(haar); worst = 0
    for _ in range(40):
        p = rng.permutation(4); s = rng.choice([-1, 1], 4)
        def pull(x, k):
            y = sum(s[q]*x[q]*E[p[q]] for q in range(4))
            return U(y, p[k]) if s[k] == 1 else H(U(y-E[p[k]], p[k]))
        for P in planes:
            a, b = p[P[0]], p[P[1]]; e = s[P[0]]*s[P[1]]*(1 if a < b else -1); R = (min(a, b), max(a, b))
            v = [pr(C(pull, P), C(pull, Q)) for Q in planes]
            for Q, z in zip(planes, v):
                a, b = p[Q[0]], p[Q[1]]; f = s[Q[0]]*s[Q[1]]*(1 if a < b else -1)
                worst = max(worst, abs(z-e*f*pr(C(U, R), C(U, (min(a, b), max(a, b))))))
            worst = max(worst, abs(S(pull, P)-S(U, R)))
        det = round(np.linalg.det(s[:, None]*E[p]))
        worst = max(worst, abs(charge(lambda P: C(pull, P))-det*charge(lambda P: C(U, P))))
    print("3) SU(%d) covariance, largest deviation %.1e" % (m, worst)); assert worst < 1e-12
