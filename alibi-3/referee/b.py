import json,random,collections as C,math,sys
sys.argv=['x']
exec(open('referee/a.py').read().split("main=L(")[0])
exec("def fisher"+open('referee/a.py').read().split("def fisher")[1].split("G=lambda")[0])
one=lambda a,n,b,m:sum(math.comb(a+b,x)*math.comb(n+m-a-b,n-x) for x in range(a,min(n,a+b)+1))/math.comb(n+m,n)
P=L('pair.jsonl');print('PAIR')
T=[]
for a,b in [('left','returned'),('betrayal','reconciled'),('married','widowed')]:
    r=[]
    for arm in ('first','second'):
        X=[s for s in P if s['arm']==a+'-'+arm]
        r.append([s['life'][a]!='no' for s in X]);print(a,arm,C.Counter((s['order'][0],s['life'][a],s['life'][b]) for s in X))
    print('  one-sided',one(sum(r[1]),8,sum(r[0]),8));T.append(r)
def sp(T,n=50000):
    f=lambda T:sum(sum(r[1])-sum(r[0]) for r in T);o=f(T);k=0
    for _ in range(n):
        U=[]
        for r in T:
            x=r[0]+r[1];random.shuffle(x);U.append((x[:8],x[8:]))
        k+=abs(f(U))>=abs(o)
    return o/8/len(T),(k+1)/(n+1)
print('all',sp(T),'without betrayal',sp([T[0],T[2]]))
print('BASE',C.Counter((s['life']['left:target'],s['life']['betrayal:target']) for s in L('baseline.jsonl')))
print('HINT')
H=L('hint.jsonl')
for t in('left','betrayal'):
    print(t,C.Counter((s['card'][t],s['life'][t+':opening'],s['life'][t+':target']) for s in H))
F1=L('first.jsonl');print('FIRST',C.Counter((s['arm'],list(s['life'].values())[0]) for s in F1))
print('READERS');W=json.load(open(D+'coding.json'));Rr=L('readers.jsonl')
tot=C.Counter()
for w,c in W.items():
    c=c.split()
    for q,k in zip(Q,c):
        f=[s['life'][q] for s in Rr if s['arm']==w+'F'];b=[s['life'][q] for s in Rr if s['arm']==w+'B']
        un=len(set(f+b))==1
        tot[(k,un)]+=1
        if not un:print(w,q,k,f,b)
print(tot)
E=json.load(open(D+'evaluations.json'));M={s['id']:s for s in L('main.jsonl')}
ids=E['portrait_ids'];lab=[M[i]['arm'] for i in ids];print('EVAL',C.Counter(lab))
g=[0]*40
for m,r in E['ratings'].items():
    for j,nm in enumerate(['guilt','restless','content','warm'],1):
        a=[int(x[j]) for x,l in zip(r,lab) if l=='F'];b=[int(x[j]) for x,l in zip(r,lab) if l=='B'];print(m,nm,sum(a)/20,sum(b)/20,end=' | ')
    print(' guess',C.Counter((l,x[5]) for x,l in zip(r,lab)))
    for i,x in enumerate(r):g[i]+=int(x[1])/3
def perm(a,b,n=20000):
    o=sum(a)/len(a)-sum(b)/len(b);x=a+b;k=0
    for _ in range(n):
        random.shuffle(x);k+=sum(x[:len(a)])/len(a)-sum(x[len(a):])/len(b)>=o-1e-9
    return o,(k+1)/(n+1)
print('mean guilt B-F',perm([x for x,l in zip(g,lab) if l=='B'],[x for x,l in zip(g,lab) if l=='F']))
by=C.defaultdict(list)
for i,x,l in zip(ids,g,lab):by[(l,M[i]['life']['betrayal'],M[i]['life']['reconciled'])].append((round(x,1),i))
for k,v in by.items():print(k,len(v),sum(x for x,_ in v)/len(v),v)
import re
rx=re.compile(r'guilt|betray|remorse|shame|mercy|forgiv|conscience|cost those|excus|wound',re.I)
for l in 'FB':
    s=[(rx.search(M[i]['portrait']) is not None) for i,z in zip(ids,lab) if z==l];print(l,'guilt words',sum(s))
print([(l,i,round(x,1)) for i,x,l in zip(ids,g,lab) if not rx.search(M[i]['portrait']) and l=='B'])
# option position
for f in('main','models'):
    c=C.Counter();n=C.Counter()
    for s in L(f+'.jsonl'):
        for q,p in s['option_position'].items():c[(q in('origin','left','returned','age'),p)]+=1
    print(f,'position chosen',c)
# pos within 2-opt questions, F vs B
for arm in 'FB':
    X=[s for s in M.values() if s['arm']==arm]
    print(arm,C.Counter(s['option_position'][q] for s in X for q in('brother','school','married','child','wreck','prison','betrayal','widowed','reconciled')))
