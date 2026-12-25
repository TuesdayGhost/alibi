# NOTE: imports slopeop.py from the parent folder; superseded by ../gaze_curve.py
# Fine-grid look at the pinned regime (state localised near slope 0 => small Y, fine cells) and the transition ratio.
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from multiprocessing import Pool
from slopeop import Mv, free
from slopeop2 import lam, saddle_q
def ex(a):
    v,Y,c=a; n=Y*c; A,B=Mv(v,Y,n),Mv(1-v,Y,n); q=saddle_q(v)
    g=lambda P:lam(v**P*A+(1-v)**P*B,q,Y)-1
    lo,hi=.72,.95; fl,fh=g(lo),g(hi)
    for _ in range(6):
        m=lo-fl*(hi-lo)/(fh-fl); fm=g(m)
        if fm>0: lo,fl=m,fm
        else: hi,fh=m,fm
    return a,m,free(v)
J=[(v,12,c) for c in(40,80) for v in(.13,.12,.115,.11,.105,.10,.095,.09,.08,.07,.06,.05,.03)]+[(v,Y,10) for v in(.15,.155,.16,.165,.17) for Y in(40,80)]
with Pool(4) as p:
    for a,e,f in p.imap(ex,J): print('v=%.3f Y=%d cells/unit=%d  exponent %.5f  free %.5f'%(*a,e,f),flush=True)
