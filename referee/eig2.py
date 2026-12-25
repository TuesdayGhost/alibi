import numpy as np,sys
from eig import rad,formula
def setup(Y,q,hf=.012,hc=.12,zc=5.):
    z1=np.arange(0,zc,hf);
    n2=int((Y-zc)/hc);z=np.log(.5)-np.concatenate([z1,zc+np.linspace(0,Y-zc,n2+1)])[::-1]
    x=np.exp(z);n=len(x);c=q+1
    W=np.zeros((n,n))
    # g linear in z on cell, f=x^q g ; int x^q g dx = int e^{cz} g dz
    W[0,0]=x[0]/c
    for k in range(1,n):
        h=z[k]-z[k-1];eh=np.exp(c*h);I0=(eh-1)/c;I1=(h*eh-(eh-1)/c)/c
        A=x[k-1] # e^{c z}=x^{q+1}; divide node f by x^q
        W[k]=W[k-1];W[k,k-1]+=A*(I0-I1/h);W[k,k]+=A*(I1/h)*(x[k-1]/x[k])**q
    return x,z,W
def rows(x,z,W,q,y):
    tot=2*W[-1];y=np.clip(y,1e-300,1);fold=y>.5;s=np.maximum(np.where(fold,1-y,y),1e-300);lz=np.log(s)
    k=np.clip(np.searchsorted(z,lz)-1,0,len(x)-2);t=(lz-z[k])/(z[k+1]-z[k]);sm=lz<z[0];t=np.clip(t,0,1)
    R=W[k]*((1-t)*(s/x[k])**(q+1))[:,None]+W[k+1]*(t*(s/x[k+1])**(q+1))[:,None]
    R[fold]=tot-R[fold];return R
def piece(x,z,W,q,v):
    lo=np.maximum(0,x-1+v);hi=np.minimum(v,x);hz=lo<=0
    L=rows(x,z,W,q,lo/v);L[hz]=0
    return (rows(x,z,W,q,hi/v)-L)/((hi-lo)/v)[:,None]
def solve(fun,a0,a1):
    f0=rad(fun(a0))[0]-1;f1=rad(fun(a1))[0]-1
    for _ in range(7):
        a2=a1-f1*(a1-a0)/(f1-f0);a0,f0=a1,f1;a1=a2;f1=rad(fun(a1))[0]-1
        if abs(f1)<1e-10:break
    return a1
if sys.argv[1]=="E":
    for v in map(float,sys.argv[2:]):
        a,q=formula(v);r=[]
        for Y,hf in [(30,.012),(60,.012),(60,.018)]:
            x,z,W=setup(Y,q,hf);A=piece(x,z,W,q,v);B=piece(x,z,W,q,1-v)
            r.append(solve(lambda a:v**a*A+(1-v)**a*B,a,a+.01))
        print("v",v,"formula %.5f"%a," ".join("%.5f"%t for t in r),"excess@60 %.5f"%(r[1]-a),flush=True)
else:
    q=2**.5-1
    for Y,hf in [(15,.03),(30,.03),(60,.03),(60,.02)]:
        x,z,W=setup(Y,q,hf);gl,gw=np.polynomial.legendre.leggauss(6)
        # v nodes: log panels both ends -> use symmetry v<->1-v folded: integrate v in (0,1)
        e=np.exp(np.concatenate([-np.arange(Y+5,3,-.5),-np.arange(3,-1e-9,-.03)]));e=np.concatenate([e,[1.]]) if e[-1]<1 else e
        def P(): 
            for a,b in zip(e[:-1],e[1:]):
                for g,w in zip(gl,gw):
                    yield (a+b)/2+(b-a)/2*g,w*(b-a)/2
        VS=[(v,w,piece(x,z,W,q,v)) for v,w in P()] if len(x)<400 else None
        def fun(a):
            M=0
            for v,w,Q in VS:M=M+2*w*v**a*Q
            return M
        print("D Y",Y,len(x),"a=%.5f"%solve(fun,.82,.83),"critical",2*2**.5-2,flush=True)
