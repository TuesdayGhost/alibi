exec(open('referee/b.py').read().split("P=L(")[0])
print('base 15/16 v uneventful 7/12',fisher(15,16,7,12),'wrong v inform',fisher(10,16,0,16),'wrong length',fisher(7,8,3,8),'hint 2-sided',fisher(12,12,7,12))
print('betrayal conseq-first: pair 7/8 vs R 6/12',fisher(7,8,6,12),'B 18/20 v R 6/12',fisher(18,20,6,12))
M=L('main.jsonl')
for w in ('patient','stubborn','hands','loyal','watchful','dry','restless','guilt','content','mercy','betray'):
    print(w,{a:sum(w in s['portrait'].lower() for s in M if s['arm']==a) for a in('F','B')})
nob=lambda s:s['life']['betrayal']
print('CF/CB life in visible text >60 words:',sum(any(x[0]=='said' and len(x[1].split())>60 for x in s['steps']) for s in M if s['arm'][0]=='C'))
