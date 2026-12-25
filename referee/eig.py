import numpy as np,sys
def grid(Y,h):
    n=int(round((Y-np.log(2))/h));z=np.log(.5)-h*np.arange(n,-1,-1);return np.exp(z)
def Fmat(x):
    # F(x_k)=int_0^{x_k} f (f=0 below x0), trapezoid
    n=len(x);dx=np.diff(x);A=np.zeros((n,n))
    W=np.zeros((n,n))
    for k in range(1,n):
        W[k]=W[k-1];W[k,k-1]+=dx[k-1]/2;W[k,k]+=dx[k-1]/2
    W[:,0]+=x[0]/2; return W
def interp_rows(x,W,y):
    # rows giving F(y), folded about 1/2
    tot=2*W[-1]
    y=np.clip(y,0,1);fold=y>.5;q=np.where(fold,1-y,y)
    k=np.clip(np.searchsorted(x,q)-1,0,len(x)-2)
    t=np.clip((q-x[k])/(x[k+1]-x[k]),0,1)
    R=W[k]*(1-t)[:,None]+W[k+1]*t[:,None]
    small=q<x[0];R[small]=W[0]*(q[small]/x[0])[:,None]
    R[fold]=tot-R[fold];return R
def op_piece(x,W,v):
    # avg over j of f(j/v)
    lo=np.maximum(0,x-1+v);hi=np.minimum(v,x)
    return (interp_rows(x,W,hi/v)-interp_rows(x,W,lo/v))/((hi-lo)/v)[:,None]
def rad(M):
    w=np.ones(len(M));B=M.copy();s=0;
    for i in range(13):
        c=np.abs(B).max();B/=c;s=s*2+0;B=B@B
        # track separately
    # use vector from high power, then Rayleigh by one step
    w=B@w;w/=w.max();u=M@w;return (u.sum()/w.sum()),w
def solve(fun,a0,a1):
    f0=rad(fun(a0))[0]-1;f1=rad(fun(a1))[0]-1
    for _ in range(6):
        a2=a1-f1*(a1-a0)/(f1-f0);a0,f0=a1,f1;a1=a2;f1=rad(fun(a1))[0]-1
        if abs(f1)<1e-9:break
    return a1
def formula(v):
    p=np.linspace(0.001,1,200001);q=p+v**p+(1-v)**p-1;i=q.argmin();return q[i],p[i]
if __name__=="__main__":
    print("E: v, formula, a(Y=20,h.03), a(Y=40,h.04), a(Y=40,h=.06)   [critical shift scales 1/Y^2]")
    for v in [.03,.05,.08,.1,.105,.11,.112,.115,.12,.13,.14,.15,.155,.16,.17,.2,.3,.5]:
        r=[]
        for Y,h in [(20,.03),(40,.04),(40,.06)]:
            x=grid(Y,h);W=Fmat(x);A=op_piece(x,W,v);B=op_piece(x,W,1-v)
            r.append(solve(lambda a:v**a*A+(1-v)**a*B,.8,.85))
        print(v,"%.5f"%formula(v)[0]," ".join("%.5f"%t for t in r),flush=True)
