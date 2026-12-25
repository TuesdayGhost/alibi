# 2. grid-free subsolution test: f=y^t h(y) (y<=1/2, symmetric); check T_a f/f >1 for all x
import numpy as np
src=open("d2.py").read().split("for p in")[0].replace("return np.interp","global LAST;LAST=(x,[rad(M)[1] for M in Ms]);return np.interp");exec(src)
print(run(60,.03,.12,4,40));x,V=LAST;ac=8**.5-2;tc=2**.5-1
P,PW=np.polynomial.legendre.leggauss(60);P=(P+1)/2;PW=PW/2
G,GW=np.polynomial.legendre.leggauss(20)
def test(a,t,deg=6):
    f=V[1]*(1-0)+0;sel=x>1e-6;h=(f/x**t)[sel];X=x[sel]
    # use shape for x>.01 only, constant h below
    B=np.stack([X**k for k in range(deg)],1);ww=(X>.003)
    c=np.linalg.lstsq(B[ww],h[ww]/h[-1],rcond=None)[0]
    hh=lambda y:sum(ck*y**k for k,ck in enumerate(c))
    def F0(y):return y**(t+1)*((3*P**(3*t+2)*PW)*hh(y[...,None]*P**3)).sum(-1)
    H=F0(np.array([.5]))[0]
    def F(y):y=np.clip(y,0,1);return np.where(y<=.5,F0(np.minimum(y,.5)),2*H-F0(np.minimum(1-y,.5)))
    res=[]
    for xx in np.concatenate([10.**np.arange(-9,-1.5,.5),np.linspace(.03,.5,40)]):
        e=np.unique(np.concatenate([[0],np.exp(-np.arange(40,2,-.4)),np.linspace(.14,.86,30),1-np.exp(-np.arange(2,30,.4)),[xx/2,2*xx if xx<.5 else 1,xx,1-xx,1-xx/2,1]]));A,b=e[:-1],e[1:]
        v=(((A+b)/2)[:,None]+((b-A)/2)[:,None]*G).ravel();w=(((b-A)/2)[:,None]*GW).ravel()
        lo=np.maximum(0,xx-1+v);hi=np.minimum(v,xx)
        r=2*(w*v**a*(F(hi/v)-F(lo/v))/((hi-lo)/v)).sum()/(xx**t*hh(xx));res.append(r)
    res=np.array(res);print("a-ac=%.2e t-tc=%.4f deg=%d min T f/f -1 = %.3e max=%.3e"%(a-ac,t-tc,deg,res.min()-1,res.max()-1),"minh",min(hh(X)));return res
for d in (6,9):
  for a,k in [(ac-.0003,.02),(ac,.01),(ac,.02),(ac+.0001,.0155),(ac+.0002,.0185),(ac+.00025,.0195),(ac+.0004,.025)]:test(a,tc+k,d)
