import numpy as np
rng = np.random.default_rng(141)
neg = count = 0
for n in (2, 4, 9):
    for _ in range(40):
        X = rng.random((n,n))
        C = X @ X.T + np.eye(n)
        u,V = np.linalg.eigh(C)
        R = (V*np.sqrt(u)) @ V.T
        X = rng.random((n,n))
        B = X @ X.T + np.eye(n)
        d = rng.uniform(.01,4)
        X = rng.random((n,n))
        F = B*np.exp(-d*(X+X.T)/2)
        W,D = R@B@R, R@F@R
        neg += int(np.linalg.eigvalsh(D)[0] < -1e-9)
        eta = np.tanh(d/2)
        E = W - (1+eta)*D
        def sv(A):
            return np.linalg.svd(A,compute_uv=False)
        for p in (2,4,10,20):
            def norm(a):
                return np.linalg.norm(a,ord=p)
            def tail(A):
                v = sv(A)
                return norm(v[1:]/v[0])
            assert norm(sv(E)) <= (eta+1e-10)*norm(sv(W))
            for A,H in ((W,D),(D,W)):
                x,y = tail(A),tail(H)
                assert x <= (1+eta)*y+eta*(1+x**p)**(1/p)+1e-10
                assert x <= np.exp(d)*y+np.expm1(d)/2+1e-10
                count += 1
for d in (.01,.5,2):
    r = np.exp(-d)
    W = np.array([[1,r],[r,1]])
    D = r*np.ones((2,2))
    assert abs(tail(W)-np.tanh(d/2)) < 1e-12
    assert tail(D) < 1e-12
print(count, neg)
