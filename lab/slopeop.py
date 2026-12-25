# Independent route: exponent P as the solution of  spectral_radius( v^P M_v + (1-v)^P M_{1-v} ) = 1,
# where M_v moves "slope" of an interval to slope of a child covering a fraction v of it.
# Coordinates: d = minority-step fraction in (0,1/2], y=-ln(2d). Mass below y=Y is dropped (that land is frozen).
import numpy as np, math
def Mv(v,Y,n):
    e=np.linspace(0,Y,n+1); hi=.5*np.exp(-e[:-1]); lo=.5*np.exp(-e[1:])
    d=.5*np.exp(-(e[:-1]+e[1:])/2)
    a=np.maximum(0,d-(1-v))/v; b=np.minimum(v,d)/v; w=(b-a)[:,None]; a=a[:,None]; b=b[:,None]
    ov=lambda L,H: np.clip(np.minimum(H,b)-np.maximum(L,a),0,None)
    return (ov(lo,hi)+ov(1-hi,1-lo))/w
def rad(M,it=4000):
    x=np.ones(M.shape[0]); r=0
    for i in range(it):
        x=M@x; r1=x.max(); x/=r1
        if i%50==0:
            if abs(r1-r)<1e-11: break
            r=r1
    return r1
def solve(f,lo=.3,hi=1.3):
    for _ in range(26):
        m=(lo+hi)/2
        if rad(f(m))>1: lo=m
        else: hi=m
    return (lo+hi)/2
def free(v):  # barrier-free prediction: min_p p+q with (v^p+(1-v)^p)/(q+1)=1
    p=np.linspace(-.99,2,300001); return (p+v**p+(1-v)**p-1).min()
if __name__=='__main__':
    print('survey v=1/2; continuum limit',free(.5))
    for Y in(20,40,80):
        M=Mv(.5,Y,20*Y); print(' Y',Y,solve(lambda P:2*.5**P*M))
    print('fixed-ratio gaze: v, exponent(Y=30), exponent(Y=60), barrier-free')
    for v in(.5,.4,.3,.25,.2,.15,.1,.05,.02):
        r=[]
        for Y in(30,60):
            A,B=Mv(v,Y,15*Y),Mv(1-v,Y,15*Y); r.append(solve(lambda P:v**P*A+(1-v)**P*B))
        print(' %.2f %.5f %.5f  %.5f'%(v,*r,free(v)),flush=True)
    x,w=np.polynomial.legendre.leggauss(60); vs=(x+1)/2; w=w/2
    for Y in(30,60):
        Ms=[Mv(v,Y,15*Y) for v in vs]
        print('wander Y',Y,solve(lambda P:sum(2*wi*v**P*m for wi,v,m in zip(w,vs,Ms))),'free',2*2**.5-2,flush=True)
