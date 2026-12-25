import numpy as np
src=open("d2.py").read().split("for p in")[0];exec(src)
# 1. Dirichlet cut-off (f=0 below x0): gives lower bounds to exponent, increasing in Y
_s=setup
def setup(Y,q,*a):
    x,z,W=_s(Y,q,*a);W=W.copy();W[:,0]-=x[0]/(q+1);return x,z,W
_r=rows
def rows(x,z,W,q,y):
    R=_r(x,z,W,q,y);yy=np.minimum(y,1-np.minimum(y,1));sm=yy<x[0]
    R[sm&(y<.5)]=0
    if (sm&(y>=.5)).any():R[sm&(y>=.5)]=2*W[-1]
    return R
for p in [(60,.03,.15,4,40),(120,.03,.25,4,40),(240,.04,.5,4,40),(240,.03,.35,4,40)]:print("Dirichlet",p,"a=%.6f excess %.2e"%((r:=run(*p)) if np.isscalar(r:=run(*p)) else np.nan,np.mean(r)-(8**.5-2)),flush=True)
