import numpy as np, itertools
rng=np.random.default_rng(1); PL=[(m,n) for m in range(4) for n in range(m+1,4)]
# (i) strip bound behind (3.3), random SU(2) fields as unit quaternions
def rq(s):
    v=rng.normal(size=3)*s; a=np.linalg.norm(v); return np.r_[np.cos(a),np.sin(a)/a*v]
mul=lambda a,b: np.r_[a[0]*b[0]-a[1:]@b[1:],a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]
inv=lambda a: np.r_[a[0],-a[1:]]
ch=lambda a: np.sqrt((1-a[0])**2+a[1:]@a[1:])
def st(x,m): y=list(x); y[m]+=1; return tuple(y)
for H,s in [(3,.2),(4,.05),(4,.6)]:
    sites=list(itertools.product(range(H),repeat=4)); U={(x,m):rq(s) for x in sites for m in range(4) if x[m]<H-1}; h={}
    for x in sites:
        p=np.array([1.,0,0,0]); y=(0,0,0,0)
        for m in range(4):
            for _ in range(x[m]): p=mul(p,U[y,m]); y=st(y,m)
        h[x]=p
    pl=lambda x,m,n: mul(mul(U[x,m],U[st(x,m),n]),mul(inv(U[st(x,n),m]),inv(U[x,n])))
    for (x,m),u in U.items():
        strip=[pl(tuple([x[i] if i<n else 0 for i in range(n)]+[k]+[0]*(3-n)),m,n) for n in range(m+1,4) for k in range(x[n])]
        assert len(strip)<=3*H and ch(mul(mul(h[x],u),inv(h[st(x,m)])))<=sum(map(ch,strip))+1e-10
print("(i) strip bound holds")
# (ii) sample rows satisfying (2.2): symbol, infinite lattice, open boxes
c0,a,b=.05,.3,.25; r=np.sqrt(1-c0); nx=[1,2,3,4,5,0]; i12=PL.index((1,2)); E=np.eye(4,dtype=int)
zs=[(1,0,0,0),(0,1,0,1),(0,0,1,0),(1,0,0,1),(0,1,0,0),(0,0,0,1)]; ee=[(0,1,0,0),(1,0,0,0),(0,0,0,1),(0,0,1,0),(1,0,0,0),(0,1,0,0)]
def sym(p):
    e=lambda z: np.exp(1j*(p@np.array(z))); lam=np.zeros((len(p),6,6),complex); d1=np.zeros((len(p),6,4),complex); q=np.exp(1j*p)-1
    for i,(m,n) in enumerate(PL):
        lam[:,i,i]+=r*(1-a+a*e(zs[i])); lam[:,i,nx[i]]+=b*(e(ee[i])-1); d1[:,i,n]+=q[:,m]; d1[:,i,m]-=q[:,n]
    dh=np.conj(np.swapaxes(d1,1,2)); Hm=c0*np.eye(6)+np.conj(np.swapaxes(lam,1,2))@lam
    return (d1@np.linalg.solve(dh@Hm@d1+q[:,:,None]*np.conj(q)[:,None,:],dh))[:,i12,i12].real
k=2*np.pi*(np.arange(24)+.5)/24; P=np.stack(np.meshgrid(k,k,k,k,indexing='ij'),-1).reshape(-1,4)
chat=np.concatenate([sym(P[j:j+20000]) for j in range(0,len(P),20000)])
print("(ii) symbol near 0, direction 1 and 0:",sym(np.array([[0,1e-3,0,0],[1e-3,0,0,0]])).round(5))
print("     grid: v, c(1,0) =",chat.mean().round(4),np.mean(chat*np.cos(P[:,0])).round(4))
def sh(F,z,t=False):
    G=np.zeros_like(F); A=tuple(slice(0,F.shape[m]-z[m]) for m in range(4)); B=tuple(slice(z[m],None) for m in range(4))
    if t: G[B]=F[A]
    else: G[A]=F[B]
    return G
def box(S):
    I=np.indices((S,)*4); em=[(I[m]<S-1)*1. for m in range(4)]; fm=[em[m]*em[n] for m,n in PL]
    an=np.prod([(I[m]>=1)&(I[m]<S-2) for m in range(4)],axis=0); Z=lambda n: [np.zeros((S,)*4) for _ in range(n)]
    d=lambda A:[fm[i]*(A[m]+sh(A[n],E[m])-sh(A[m],E[n])-A[n]) for i,(m,n) in enumerate(PL)]
    def dT(F):
        A=Z(4)
        for i,(m,n) in enumerate(PL): f=fm[i]*F[i]; A[m]+=f-sh(f,E[n],1); A[n]+=sh(f,E[m],1)-f
        return [em[m]*A[m] for m in range(4)]
    def Hop(F):
        o=[c0*fm[i]*F[i] for i in range(6)]
        for i in range(6):
            w=an*(r*((1-a)*F[i]+a*sh(F[i],zs[i]))+b*(sh(F[nx[i]],ee[i])-F[nx[i]])); o[i]+=r*((1-a)*w+a*sh(w,zs[i],1)); o[nx[i]]+=b*(sh(w,ee[i],1)-w)
        return [fm[i]*o[i] for i in range(6)]
    x=(S//2-1,)+(S//2,)*3; u=Z(6); u[i12][x]=1; dot=lambda X,Y: sum((s*t).sum() for s,t in zip(X,Y))
    A=Z(4); R=dT(u); p=R; rr=dot(R,R)
    while rr>1e-16:
        q=dT(Hop(d(p))); al=rr/dot(p,q); A=[s+al*t for s,t in zip(A,p)]; R=[s-al*t for s,t in zip(R,q)]; rn=dot(R,R); p=[s+rn/rr*t for s,t in zip(R,p)]; rr=rn
    f=d(A)[i12]; return f[x].round(4),f[(x[0]+1,)+x[1:]].round(4)
for S in (8,12,16): print("     box",S,box(S))
# (iii) inclusion of Lemma 1 for random drifts
kap,bar,ep,n=.6,50.,.12,6000; J=4+np.arange(n)//25; L=np.log(2*np.floor(np.exp(3+.003*J))+1); s=np.r_[0,np.cumsum(L)]; dm=np.minimum(kap/4,1/J**2.); N=n-2
m=next(i for i in range(n) if s[i]>=ep*s[N] and dm[i]<=kap*ep/8); ok=s[m]<=2*ep*s[N]
for t in range(200):
    D=(L*dm*rng.choice([-1,1,rng.uniform(-1,1)],size=n))[m:N].sum(); base=kap*(s[N]-s[m])+D
    ok&=.75*bar+.625*kap*s[m]+base<=kap*s[N] and 1.25*bar+1.5*kap*s[m]+base>=kap*s[N+1]
print("(iii) inclusion holds in 200 trials:",bool(ok))
