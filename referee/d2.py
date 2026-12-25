import numpy as np,sys
sys.argv=["x","none"]
src=open("eig2.py").read().split('if sys.argv[1]=="E"')[0];exec(src)
q=2**.5-1;As=[.822,.826,.830,.834];gl,gw=np.polynomial.legendre.leggauss(8)
def run(Y,hf,hc,zc,pv,q=q):
    x,z,W=setup(Y,q,hf,hc,zc);n=len(x);Ms=[np.zeros((n,n)) for _ in As]
    base=np.concatenate([np.exp(-np.arange(Y+6,2,-.6)),np.linspace(np.exp(-2.),1-np.exp(-2.),pv),1-np.exp(-np.arange(2,12,.6)),[1.]])
    for k in range(n):
        X=x[k];e=np.unique(np.concatenate([base,[X,1-X]]));a,b=e[:-1],e[1:]
        v=((a+b)/2)[:,None]+((b-a)/2)[:,None]*gl;w=(((b-a)/2)[:,None]*gw).ravel();v=v.ravel()
        lo=np.maximum(0,X-1+v);hi=np.minimum(v,X)
        L=rows(x,z,W,q,lo/v);L[lo<=0]=0
        P=(rows(x,z,W,q,hi/v)-L)/((hi-lo)/v)[:,None]
        for M,A in zip(Ms,As):M[k]=(2*w*v**A)@P
    r=[np.log(rad(M)[0]) for M in Ms]
    return np.interp(0,r[::-1],As[::-1]) if r[0]>r[-1] else r
for p in [(15,.03,.12,4,40),(30,.03,.12,4,40),(30,.03,.06,4,40),(30,.015,.12,4,80),(60,.03,.12,4,40),(120,.03,.25,4,40),(60,.03,.12,4,40,.35)]:
    print(p,"a=%.6f"%run(*p),"crit 0.828427",flush=True)
