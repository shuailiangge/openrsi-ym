"""Consistency checks (NumPy). They do not test the Lean input.
1) q_inv = sum_P q_PP spans the vectors of Sym^2(Lambda^2) fixed by all 384 signed permutations.
2) For a symmetrized 1x2 Wilson loop f and SU(2), SU(3): f-1+(1/3)sum_P 2S_P vanishes to order h^4 on radial potentials rescaled by h.
3) The recursion behind Lemma 2, with random multipliers, stays below the stated product."""
import itertools as it, numpy as np
rng=np.random.default_rng(20261228)
pl=list(it.combinations(range(4),2)); pos={p:i for i,p in enumerate(pl)}; pq=[(a,b) for a in range(6) for b in range(a,6)]
sp=[(p,s) for p in it.permutations(range(4)) for s in it.product((1,-1),repeat=4)]
def lam2(p,s):                                  # action on coordinate planes
    M=np.zeros((6,6))
    for i,(m,n) in enumerate(pl):
        a,b=p[m],p[n]; e=s[m]*s[n]
        if a>b: a,b,e=b,a,-e
        M[pos[a,b],i]=e
    return M
R=np.zeros((21,21))
for p,s in sp:
    M=lam2(p,s)
    for j,(c,d) in enumerate(pq):               # q_cd -> product of the images
        for a in np.nonzero(M[:,c])[0]:
            for b in np.nonzero(M[:,d])[0]: R[pq.index((min(a,b),max(a,b))),j]+=M[a,c]*M[b,d]/len(sp)
v=np.array([float(a==b) for a,b in pq])
print("1) rank of the average:",np.linalg.matrix_rank(R),"; q_inv fixed:",np.allclose(R@v,v)); assert np.linalg.matrix_rank(R)==1 and np.allclose(R@v,v)
def alg(n):
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); X=(X-X.conj().T)/2; return X-np.trace(X)/n*np.eye(n)
def expm(X): w,V=np.linalg.eigh(-1j*X); return (V*np.exp(1j*w))@V.conj().T
def anti(n):
    F=np.zeros((4,4,n,n),complex)
    for m,k in pl: F[m,k]=alg(n); F[k,m]=-F[m,k]
    return F
for n in (2,3):
    F0,F1=anti(n)*.5,[anti(n)*.3 for _ in range(4)]
    def A(x,m): return sum(x[k]*(F0[k,m]/2+sum(x[r]*F1[r][k,m] for r in range(4))/3) for k in range(4))
    def run(h):
        cache={}
        def link(x,m):                          # ordered exponential from x to x+e_m, fourth-order steps
            if (x,m) not in cache:
                U=np.eye(n,dtype=complex); K=6; e=np.eye(4)[m]; g=np.sqrt(3)/6
                for k in range(K):
                    a,b=[h*A(h*(np.array(x)+(k+.5+z*g)/K*e),m)/K for z in (-1,1)]
                    U=U@expm((a+b)/2+np.sqrt(3)/12*(a@b-b@a))
                cache[x,m]=U
            return cache[x,m]
        def loop(st):                           # product along unit steps (axis,sign) from 0
            x=(0,0,0,0); U=np.eye(n,dtype=complex)
            for m,s in st:
                y=tuple(c+s*(i==m) for i,c in enumerate(x)); U=U@(link(x,m) if s>0 else link(y,m).conj().T); x=y
            return np.trace(U).real/n
        # average over the signed permutations of a loop based at 0
        av=lambda path:np.mean([loop([(p[m],s[p[m]]*e) for m,e in path]) for p,s in sp])
        return av([(0,1),(0,1),(1,1),(0,-1),(0,-1),(1,-1)]),av([(0,1),(1,1),(0,-1),(1,-1)])
    out=[]
    for h in (.2,.1,.05):
        f,P=run(h); out.append((1-f-4*(1-P),(1-f)/(1-P)))     # sum_P 2S_P = 12(1-P), so lambda=-1/3 in Lemma 3
    print("2) SU(%d): ratio (1-f)/(1-P) ->"%n,[round(float(o[1]),4) for o in out],"; remainder exponents",[round(float(np.log2(abs(out[i][0]/out[i+1][0]))),2) for i in (0,1)])
    assert abs(out[-1][1]-4)<.05 and np.log2(abs(out[1][0]/out[2][0]))>4.7
worst=0
for t in range(2000):
    n=rng.integers(1,6); K=1+rng.exponential(5,size=n); ex=np.minimum(1,rng.exponential(.3,size=n)); c=r=1.; bound=2.
    for k,e in zip(K,ex):
        a=np.where(rng.random(4)<.8,1,rng.random(4)); c,r=a[0]*k*c+a[1]*e*(c+r),a[2]*k*c+a[3]*e*r; bound*=3*k
    worst=max(worst,c/bound)
print("3) largest ratio to the bound:",round(float(worst),3)); assert worst<=1
