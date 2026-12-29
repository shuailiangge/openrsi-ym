"""Consistency checks (NumPy). They do not test the Lean input.
1) the connected free two-point matrix of the 21 quadratic labels is invertible at x=(1,1,1,1);
2) a solvable model with degenerate vacuum: a chain whose transfer matrix is a direct sum of blocks
   with the same top eigenvalue. Chessboard norms on long rings are compared with every pure phase."""
import itertools as it, numpy as np
rng=np.random.default_rng(20261227)
# 1) free curvature two-point matrix K=(pi^2|x|^4)^-1 Lambda^2 I and Sym^2 K
x=np.ones(4); r2=x@x; I=np.eye(4)-2*np.outer(x,x)/r2; pl=list(it.combinations(range(4),2))
K=np.array([[I[m,a]*I[n,b]-I[m,b]*I[n,a] for a,b in pl] for m,n in pl])/(np.pi**2*r2**2)
pq=[(P,Q) for P in range(6) for Q in range(P,6)]
M=3*np.array([[K[P,R]*K[Q,S]+K[P,S]*K[Q,R] for R,S in pq] for P,Q in pq])   # dim su(2)=3
print("1) rank",np.linalg.matrix_rank(M),"of 21; smallest singular value",np.linalg.svd(M)[1].min())
# 2) chain with spins 1..q, positive transfer matrix T, cells of s spins, link reflections
def block(q):
    A=rng.normal(size=(q,q)); S=np.exp(.4*(A+A.T)); S=S@S            # positive entries, positive definite
    w,v=np.linalg.eigh(S); return S/w[-1], v[:,-1]*np.sign(v[0,-1])
worst=[0,0,0]
for trial in range(300):
    qs=[2,3,2]; B=[block(q) for q in qs]; q=sum(qs); T=np.zeros((q,q)); vac=[]; o=0
    for (S,v),n in zip(B,qs):
        T[o:o+n,o:o+n]=S; u=np.zeros(q); u[o:o+n]=v; vac.append(u); o+=n
    w,V=np.linalg.eigh(T); R=V@np.diag(np.sqrt(np.clip(w,0,None)))@V.T  # T^(1/2): cut through a link
    g=lambda: rng.normal(size=q)+1j*rng.normal(size=q)+rng.normal()*3
    # cell operator of F=f1(s1)f2(s2)f3(s3)-c ; the reflected conjugate copy is the adjoint
    F=lambda f,c:(R@np.diag(f[0])@T@np.diag(f[1])@T@np.diag(f[2])@R)-c*np.linalg.matrix_power(T,3)
    f=[g()*.5,g()*.5,g()*.5]; A=F(f,0); c=np.mean([u@A@u for u in vac])*rng.uniform(0,1); A=F(f,c)
    n=400000; ev=np.linalg.eigvalsh(A@A.conj().T).clip(0)               # ring of n cells, n even
    norm=np.exp((np.log((ev/ev.max())**(n/2)@np.ones(q))+n/2*np.log(ev.max())-np.log(sum(w**(3.*n))))/n)
    N=sum(np.outer(u,u) for u in vac)
    for u in vac:
        worst[0]=max(worst[0],abs(u@A@u)/norm)                        # |omega(F)| <= norm
        worst[1]=max(worst[1],np.linalg.norm(N@A@u)/norm)             # zero-energy part of [F]
        worst[2]=max(worst[2],np.linalg.norm(A@u)/norm)               # two adjacent mirror cells
print("2) largest ratios divided by 3^(1/n) (must be <= 1):",np.array(worst)/3**(1/n)); assert max(worst)<=3**(1/n)*(1+1e-9)
