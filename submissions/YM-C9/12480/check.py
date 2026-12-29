"""Consistency checks (NumPy). They do not test the Lean input.
1) Section 3: for random one-step drifts the prescribed coupling lies between the end points of the arc, and D_N is large enough.
2) Lemma 2: the recursion with random multipliers stays below 2 c^N.
3) Section 6: tilings with all points 3s away from the walls and in distinct cells exist.
4) Scaling in the free theory: the lattice Maxwell curvature correlation tends to 1/(pi^2 t^4), so that of its square decays like t^(-8)."""
import numpy as np
rng=np.random.default_rng(20261229)
kap=11*9/(12*np.pi**2); bad=0; worst=9.
for t in range(4000):
    eta=10**rng.uniform(-3,-1.2); logL=rng.uniform(3,40); beta=kap*logL/eta*rng.uniform(1.01,50)
    b=8*eta*beta; N=int((beta-b)//(kap*logL)); d=eta*kap*logL
    mode=rng.integers(3); step=(lambda:N*d if mode==0 else -N*d if mode==1 else (rng.uniform(-d,d,min(N,2000)).sum()))
    left=.75*b+N*kap*logL+step(); right=1.25*b+N*kap*logL+step()
    bad+=not(left<=beta<=right); worst=min(worst,(N*logL-((1-8*eta)*beta/kap-logL)))
print("1) failures:",bad,"; min of s_N minus its lower bound:",round(worst,6)); assert bad==0 and worst>=-1e-9
w=0
for t in range(2000):
    n=rng.integers(1,30); K=1+rng.exponential(5); cs=64*K*K; c=r=1.; lb=np.log(2)
    for _ in range(n):
        a=rng.random(4); e=rng.random(); c,r=a[0]*K*c+a[1]*e*(c+r),a[2]*K*c+a[3]*e*r; lb+=np.log(cs)
    w=max(w,np.log(c+r)-lb)
print("2) largest log ratio to the bound:",round(w,3)); assert w<=0
fail=0
for t in range(3000):
    n=rng.integers(2,6); s=int(rng.choice([1,3,9,27])); Lb=int(7*n+rng.integers(1,30))|1; Sd=s*Lb
    x=np.cumsum(rng.integers(Sd,3*Sd,size=(n,4))*np.eye(4,dtype=int)[rng.integers(4,size=n)],axis=0)+rng.integers(0,Sd,4)
    cells=[]
    for a in range(4):
        z=[o for o in range(Sd) if all(3*s<=(v-o)%Sd<Sd-3*s for v in x[:,a])]
        if not z: fail+=1; break
        cells.append((x[:,a]-z[0])//Sd)
    else: fail+=len({tuple(c) for c in np.array(cells).T})<n
print("3) failures:",fail); assert fail==0
M=64; q=2*np.pi*np.arange(M)/M; k2=2-2*np.cos(q); A=k2[:,None]+k2[None,:]          # directions 0,3 and 1,2
c0=np.zeros(M)                                                                    # sum over q1,q2,q3 at each q0
P=A                                                                               # k1^2+k2^2
for i in range(M):
    D=P[:,:,None]+k2[None,None,:]+k2[i]; D[D==0]=np.inf; c0[i]=(P[:,:,None]/D).sum()/M**3
c=np.fft.ifft(c0).real; ts=np.array([3,4,5,6,8])
print("4) pi^2 t^4 c(t):",[(int(t),round(float(np.pi**2*t**4*c[t]),3)) for t in ts]); assert abs(np.pi**2*6**4*c[6]-1)<.25
