# Final growth exponent vs gaze fraction v (replaces optimum.py, whose Y=12 cut-off biased values low by ~0.001)
from recheck import job
from multiprocessing import Pool
J=[(v,Y,130,14) for v in(.03,.05,.07,.09,.10,.105,.11,.115,.12,.13,.14) for Y in(40,)]+[(v,90,100,12) for v in(.15,.155,.16,.165,.5)]
if __name__=='__main__':
    import recheck
    with Pool(4) as p:
        for a,n,m in p.imap(job,J): print('v=%.3f exponent %.5f'%(a[0],m),flush=True)
