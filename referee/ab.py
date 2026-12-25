import itertools
from fractions import Fraction as Fr
from collections import defaultdict
L=4
def lands(free):
    return [h for s in itertools.product((1,-1),repeat=L) for h in [tuple([0]+list(itertools.accumulate(s)))] if free or h[-1]==0]
def law(order,T):
    d={};
    def rec(S,p,i):
        if len(S)==1 or i==len(order):
            for h in S:d[h]=d.get(h,0)+p/len(S)
            assert len(S)==1 or i==len(order);return
        vals=sorted({h[order[i]] for h in S})
        for v in vals:rec([h for h in S if h[order[i]]==v],p/len(vals),i+1)
    rec(T,Fr(1),0);return d
for free in (True,False):
    T=lands(free);laws=defaultdict(list)
    for o in itertools.permutations(range(1,L+1)):laws[tuple(sorted(law(o,T).items()))].append(o)
    u=tuple(sorted((h,Fr(1,len(T))) for h in T))
    print("free" if free else "pinned","distinct laws",len(laws),"walk L->R uniform:",(1,2,3,4) in laws.get(u,[]),"orders giving uniform:",len(laws.get(u,[])))
