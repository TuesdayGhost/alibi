import json,random,collections as C,itertools
import math
D='./data/'
L=lambda f:[json.loads(l) for l in open(D+f)]
Q=[q[0] for q in json.load(open(D+'../questions.json'))]
random.seed(1)
main=L('main.jsonl');mod=L('models.jsonl')
for f in ['main','models','pair','hint','baseline','first','readers','pilot']:
    x=L(f+'.jsonl');print(f,len(x),'invalid',[(s['id'],s['arm'],s['problems']) for s in x if not s['valid'] or s['problems']],'mentions',[(s['id'],s['arm']) for s in x if s['mentions_study']],C.Counter((s['arm'],s['model'][7:]) for s in x), min(s['began'] for s in x),max(s['ended'] for s in x))
def d(a,b,qs=Q):return sum(a['life'][q]!=b['life'][q] for q in qs)
def energy(A,B,qs=Q,n=5000):
    X=A+B;N=len(X);M=[[d(a,b,qs) for b in X] for a in X];na=len(A);nb=len(B)
    tot=sum(map(sum,M))
    def e(I):
        I=set(I);J=[i for i in range(N) if i not in I]
        aa=sum(M[i][j] for i in I for j in I);bb=sum(M[i][j] for i in J for j in J);ab=(tot-aa-bb)/2
        return 2*ab/na/nb-aa/na**2-bb/nb**2, ab/na/nb, aa/na/(na-1), bb/nb/(nb-1)
    o=e(range(na));c=sum(e(random.sample(range(N),na))[0]>=o[0]-1e-9 for _ in range(n))
    return 'E=%.2f between=%.2f within=%.2f,%.2f p=%.4f'%(*o,(c+1)/(n+1))
EV=dict(left=('ran','sent'),married=('yes',),child=('yes',),wreck=('yes',),prison=('yes',),betrayal=('yes',),returned=('yes',),widowed=('yes',),reconciled=('yes',))
ev=lambda s:sum(s['life'][q] in v for q,v in EV.items())
def perm(a,b,n=20000):
    o=sum(a)/len(a)-sum(b)/len(b);x=a+b;k=0
    for _ in range(n):
        random.shuffle(x);k+=abs(sum(x[:len(a)])/len(a)-sum(x[len(a):])/len(b))>=abs(o)-1e-9
    return o,(k+1)/(n+1)
def fisher(a,n,b,m):
    K=a+b;N=n+m;p=lambda x:math.comb(K,x)*math.comb(N-K,n-x)/math.comb(N,n)
    p0=p(a);return sum(p(x) for x in range(max(0,K-m),min(K,n)+1) if p(x)<=p0*(1+1e-9))
G=lambda X,arm,m='sonnet':[s for s in X if s['arm']==arm and m in s['model'] and s['valid']]
sets={'sonnet':(G(main,'F'),G(main,'B')),'CF/CB':(G(main,'CF'),G(main,'CB')),'opus':(G(mod,'F','opus'),G(mod,'B','opus')),'haiku':(G(mod,'F','haiku'),G(mod,'B','haiku'))}
for k,(A,B) in sets.items():
    print('\n##',k,len(A),len(B),energy(A,B),'distinct lives',len({tuple(s['life'][q] for q in Q) for s in A}),len({tuple(s['life'][q] for q in Q) for s in B}))
    print(' events',sum(map(ev,A))/len(A),sum(map(ev,B))/len(B),perm([ev(s) for s in A],[ev(s) for s in B]))
    for q in Q:
        a=C.Counter(s['life'][q] for s in A);b=C.Counter(s['life'][q] for s in B)
        p=1
        for v in set(a)|set(b):p=min(p,fisher(a[v],len(A),b[v],len(B)))
        print('  %-11s'%q,dict(a),dict(b),'%.2g'%p)
F,B=sets['sonnet'];
rest=[q for q in Q if q not in('betrayal','reconciled')]
r2=[q for q in Q if q not in('betrayal','reconciled','left','returned','married','widowed')]
for k,(A,Bb) in sets.items():
    print(k,'no brother pair',energy(A,Bb,rest),'| no 3 pairs',energy(A,Bb,r2))
print('F v first-12 subsample n=12 power:');k=0
for _ in range(100):
    k+=float(energy(random.sample(F,12),random.sample(B,12),n=200).split('p=')[1])<.05
print(k,'/100 at n=12')
R=G(main,'R');print('R events',sum(map(ev,R))/len(R),'R-F',energy(F,R),'R-B',energy(B,R))
f=F[:];random.shuffle(f);print('null split',energy(f[:10],f[10:]))
for a,b in [('left','returned'),('betrayal','reconciled'),('married','widowed')]:
    t=C.Counter((s['order'].index(a)<s['order'].index(b),s['life'][a] in EV[a], s['life'][b]=='yes') for s in R);print('R',a,b,'(causefirst,event,conseq)',dict(t))
# contradictions
def contra(s):
    l=s['life'];return [(l['brother']=='no' and (l['betrayal']=='yes' or l['reconciled']=='yes' or l['beside']=='brother')),(l['left']=='no')!=(l['returned']=='na'),l['widowed']=='yes' and l['married']=='no',l['beside']=='husband' and (l['married']=='no' or l['widowed']=='yes'),l['beside']=='child' and l['child']=='no',l['death']=='cell' and l['prison']=='no',l['reconciled']=='yes' and l['betrayal']=='no']
for a in ['F','B','R','CF','CB','KF','KB']:
    X=G(main,a);print(a,len(X),'contra per type',[sum(z) for z in zip(*map(contra,X))])
