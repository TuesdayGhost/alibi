# collocation: f(x)=sum c_k x^{t+e_k} on x<=1/2, symmetric; exact F. Find a with T_a f=f, t = decaying (upper) root of (a-t+1)(t+1)=2
import numpy as np
G,GW=np.polynomial.legendre.leggauss(20);ac=8**.5-2;tc=2**.5-1
def mats(a,t,ex,X):
    ex=np.asarray(ex)
    H=.5**(t+ex+1)/(t+ex+1)
    def F(y):
        y=np.clip(y,0,1)[:,None];m=np.minimum(y,1-y);p=m**(t+ex+1)/(t+ex+1);return np.where(y<=.5,p,2*H-p)
    T=[];B=[]
    for xx in X:
        e=np.unique(np.concatenate([[0],np.exp(-np.arange(40,2,-.4)),np.linspace(.14,.86,30),1-np.exp(-np.arange(2,30,.4)),xx*np.array([.5,.8,.9,.97,1,1.03,1.1,1.25,1.6,2,2.5]) ,1-xx*np.array([.5,.8,.9,.97,1,1.03,1.1,1.25,1.6,2]),[1]]));e=e[(e>=0)&(e<=1)];A,b=e[:-1],e[1:]
        v=(((A+b)/2)[:,None]+((b-A)/2)[:,None]*G).ravel();w=(((b-A)/2)[:,None]*GW).ravel()
        lo=np.maximum(0,xx-1+v);hi=np.minimum(v,xx)
        T.append(((2*w*v**a/((hi-lo)/v))[:,None]*(F(hi/v)-F(lo/v))).sum(0)/xx**t);B.append(xx**ex)
    return np.array(T),np.array(B)
X=np.concatenate([10.**np.arange(-5,-1.4,.25),np.linspace(.04,.5,40)])
def smin(k,n):
    t=tc+k;a=t-1+2/(t+1);ex=np.concatenate([np.arange(n),a+1-t+np.arange(n)])
    T,B=mats(a,t,ex,X);M=T-B;
    # constrain c_0=1: least squares
    c=np.linalg.lstsq(M[:,1:],-M[:,0],rcond=1e-12)[0];r=M[:,0]+M[:,1:]@c;return a,np.abs(r).max(),ex,np.r_[1,c]
for n in (3,4,5):
    best=min((smin(k,n)[1],k) for k in np.arange(-.03,.0401,.002));k0=best[1]
    best=min((smin(k,n)[1],k) for k in np.linspace(k0-.002,k0+.002,21))
    print("n",n,"kappa %.5f maxres %.2e a=%.6f a-ac=%.2e; residual at kappa=0: %.2e"%(best[1],best[0],smin(best[1],n)[0],smin(best[1],n)[0]-ac,smin(0.,n)[1]),flush=True)
# explicit subsolution at a slightly below that value, on denser unseen points
k=best[1];a,_,ex,c=smin(k,5);t=tc+k
XX=np.concatenate([10.**np.arange(-10,-1.6,.13),np.linspace(.026,.5,90)])
for aa in (ac,(a+ac)/2,a+(a-ac)/2):
    T,B=mats(aa,t,ex,XX);r=(T@c)/(B@c);print("a-ac=%.2e  min Tf/f-1=%.2e max=%.2e  min h=%.4f"%(aa-ac,r.min()-1,r.max()-1,(B@c).min()))
