# compare.py COMMITTED NEW: same text, numbers equal to 1e-3 relative (or 2e-4 absolute, for tiny values)
import sys,re,glob,os
a,b=sys.argv[1:]; num=re.compile(r'[-+]?\d+\.?\d*(?:e[-+]?\d+)?'); bad=0
for f in sorted(glob.glob(b+'/*.txt')):
    n=os.path.basename(f); s,t=open(os.path.join(a,n)).read(),open(f).read()
    x,y=num.findall(s),num.findall(t); ok=len(x)==len(y)>0 and num.sub('#',s)==num.sub('#',t)
    worst=max((abs(float(p)-float(q))/max(abs(float(p)),.2) for p,q in zip(x,y)),default=9)
    ok=ok and worst<1e-3; bad+=not ok
    print(('ok  ' if ok else 'DIFF'),n.ljust(22),len(x),'numbers, worst difference %.1e'%worst)
sys.exit(bad>0)
