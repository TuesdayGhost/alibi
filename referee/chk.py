src=open("col.py").read().split("for n in (3")[0];exec(src)
a,_,ex,c=smin(.0166,5);t=tc+.0166
def f(y):
    y=np.minimum(y,1-y);return (y[...,None]**(t+ex)*c).sum(-1)
n=6000;v=((np.arange(n)+.5)/n);J=((np.arange(500)+.5)/500)
for xx in (.5,.35,.2,.08):
    tot=0
    # v=u^2 graded to 0
    for u in np.array_split(v,60):
        V=u*u*(3-2*u);jac=6*u*(1-u)
        lo=np.maximum(0,xx-1+V);hi=np.minimum(V,xx);y=(lo[:,None]+(hi-lo)[:,None]*J)/V[:,None]
        tot+=2*(V**ac*jac*f(np.clip(y,1e-300,1)).mean(1)).sum()/n
    print(xx,"direct 2D: Tf/f-1 at a_c = %.3e"%(tot/f(np.array(xx))-1))
