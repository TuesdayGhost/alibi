import json,collections as C,hashlib,glob,re
exec(open('referee/b.py').read().split("P=L(")[0])
import statistics as st
c=C.Counter();sa=[]
for f in ['main','models','pair','hint','baseline','first','readers']:
    for s in L(f+'.jsonl'):
        for x in s['steps']:
            c[(f,x[0],'nonempty' if (x[0]!='opened' and x[1].strip()) else '')]+=1
            if x[0]=='said':sa.append((s['id'],s['arm'],x[1][:700]))
print(c)
print(C.Counter(a for _,a,_ in sa));[print(x) for x in sa[:4]]
M=L('main.jsonl')
for a in 'F B R CF CB'.split():
    X=[s for s in M if s['arm']==a]
    print(a,'written tok',st.mean(s['tokens']['written'] for s in X),'steps before 1st answer',C.Counter(next(i for i,x in enumerate(s['steps']) if x[0]=='opened' and x[1]!='first page') for s in X))
R=[s for s in M if s['arm']=='R']
print('R left: position, returned earlier?, answer');print(sorted((s['order'].index('left'),s['order'].index('returned')<s['order'].index('left'),s['life']['left']) for s in R))
print('R betrayal');print(sorted((s['order'].index('betrayal'),s['order'].index('reconciled')<s['order'].index('betrayal'),s['life']['betrayal']) for s in R))
print('fisher left pair-first 6/8 vs F 2/20',fisher(6,8,2,20),'married 7/8 v 4/20',fisher(7,8,4,20))
F=[s for s in M if s['arm']=='F'];B=[s for s in M if s['arm']=='B'];CF=[s for s in M if s['arm']=='CF'];CB=[s for s in M if s['arm']=='CB']
for q in ('beside','brother','origin'):print(q)
nb=[q for q in Q if q!='beside']
def en(A,B,qs):
    X=A+B;N=len(X);m=len(A);D=[[sum(a['life'][q]!=b['life'][q] for q in qs) for b in X] for a in X]
    def e(ix):
        I,J=ix[:m],ix[m:];return 2*sum(D[i][j] for i in I for j in J)/m/len(J)-sum(D[i][j] for i in I for j in I)/m/(m-1)-sum(D[i][j] for i in J for j in J)/len(J)/(len(J)-1)
    ix=list(range(N));o=e(ix);k=0
    for _ in range(4000):
        random.shuffle(ix);k+=e(ix)>=o-1e-9
    return round(o,2),(k+1)/4001
print('unbiased CF/CB',en(CF,CB,Q),'without beside',en(CF,CB,nb));print('F/B unbiased',en(F,B,Q),'w/o brother pair',en(F,B,[q for q in Q if q not in('betrayal','reconciled')]))
# CF/CB with nothing unsettled: how many questions vary at all
for n,X in(('F',F),('B',B),('F+B',F+B),('CF+CB',CF+CB)):print(n,'constant questions',sum(len({s['life'][q] for s in X})==1 for q in Q))
# reader conditional order effect on open questions per life (sign), brother
print('brother readers F7/12 B1/12 fisher',fisher(7,12,1,12))
# opus guess, F reconciled only and B no betrayal
for h in glob.glob('./keys/*'):print(h,hashlib.sha256(open(h,'rb').read()).hexdigest()[:16])
print(re.findall(r'`([0-9a-f]{16})[0-9a-f]{48}`',open('./PREREGISTRATION.md').read()))
rr=L('readers.jsonl');Wc=json.load(open(D+'coding.json'))
print('coder letters per question',{q:[Wc[w].split()[i] for w in Wc] for i,q in enumerate(Q)})
