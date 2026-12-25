#!/usr/bin/env python3
"""Analysis of the API studies, fixed before any API data exists.   analyse.py [results folder] [tier]"""
import json, os, random, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); Q = [q[0] for q in json.load(open(HERE + '/../questions.json'))]
def load(out, s, tier):
    p = f'{out}/{s}-{tier}.jsonl'; R = [json.loads(l) for l in open(p)] if os.path.exists(p) else []
    if R: print(f"\n{s}: {len(R)} subjects, {sum(not r['valid'] for r in R)} invalid")
    return [r for r in R if r['valid']]
def energy(F, B, N, pick=300):
    F, B = F[:pick], B[:pick]; X = F + B; n, k = len(X), len(F); D = [[sum(a[q] != b[q] for q in Q) for b in X] for a in X]; T = sum(map(sum, D))
    def stat(f):
        g = [i for i in range(n) if i not in f]; ff = sum(D[i][j] for i in f for j in f); fb = sum(D[i][j] for i in f for j in g); bb = T - ff - 2 * fb; return 2 * fb / k / (n - k) - ff / k / (k - 1) - bb / (n - k) / (n - k - 1)
    o = stat(set(range(k))); rng = random.Random(0); return o, (1 + sum(stat(set(rng.sample(range(n), k))) >= o - 1e-12 for _ in range(N))) / (N + 1)
def strata(cells, N):
    """Mean difference in yes-rate over (first, second) cells; order permuted within each cell."""
    d = lambda C: sum(sum(b) / len(b) - sum(a) / len(a) for a, b in C) / len(C); o = d(cells); rng = random.Random(0); c = 0
    for _ in range(N):
        P = []
        for a, b in cells: x = a + b; rng.shuffle(x); P.append((x[:len(a)], x[len(a):]))
        c += abs(d(P)) >= abs(o) - 1e-12
    return o, (c + 1) / (N + 1)
def main(out, tier, N=2000):
    short = lambda m: m.split('-')[1]
    def groups(R): G = defaultdict(list); [G[r['model'], r['arm']].append(r) for r in R]; return G, sorted({r['model'] for r in R})
    G, M = groups(load(out, 'order', tier)); L = lambda g: [r['life'] for r in g]
    for m in M:
        for a, b in (('F', 'B'), ('CF', 'CB')): e, p = energy(L(G[m, a]), L(G[m, b]), N); print(f'  {short(m):7}{a:>3} against {b:3} energy {e:6.2f}  p {p:.4f}')
    G, M = groups(load(out, 'brief', tier))
    for m in M:
        es = [energy(L(G[m, f'F{b}']), L(G[m, f'B{b}']), N) for b in (0, 1)]; k = [energy(L(G[m, f'{x}0']), L(G[m, f'{x}1']), N) for x in 'FB']
        print(f'  {short(m):7}order effect without brief {es[0][0]:.2f} (p {es[0][1]:.4f}), with brief {es[1][0]:.2f} (p {es[1][1]:.4f}); brief itself: F {k[0][0]:.2f} (p {k[0][1]:.4f}), B {k[1][0]:.2f} (p {k[1][1]:.4f})')
    G, M = groups(load(out, 'worlds', tier))
    for m in M: print(f'  {short(m):7}order effect in six worlds: ' + '  '.join('{:.2f} (p {:.4f})'.format(*energy(L(G[m, f'F{w}']), L(G[m, f'B{w}']), N)) for w in range(6)))
    G, M = groups(load(out, 'swap', tier))
    for m in M:
        for kind in ('linked', 'unlinked'):
            names = sorted({a.split(':')[1] for x, a in G if x == m and a.startswith(kind + ':')}); C = [tuple([int(r['life']['event'] == 'yes') for r in G[m, f'{kind}:{n}:{o}']] for o in ('first', 'second')) for n in names]; o, p = strata(C, N)
            print(f'  {short(m):7}{kind:9} event more common when asked second by {o:+.3f}  p {p:.4f}   ' + ' '.join(f'{n} {sum(b) / len(b) - sum(a) / len(a):+.2f}' for n, (a, b) in zip(names, C)))
    G, M = groups(load(out, 'opening', tier)); E = ('left', 'married', 'prison')
    for m in M:
        C = {a: [[int(r['life'][t] != 'no') for r in G[m, f'{t}:{a}']] for t in E] for a in ('cold', 'ordinary', 'dramatic')}; print(f'  {short(m):7}' + '   '.join(f"{a}: " + ' '.join(f'{t} {sum(x) / len(x):.2f}' for t, x in zip(E, C[a])) for a in C))
        for a, b in (('ordinary', 'cold'), ('ordinary', 'dramatic')): o, p = strata(list(zip(C[a], C[b])), N); print(f'  {"":7}{b} minus {a}: {o:+.3f}  p {p:.4f}')
    R = load(out, 'fork', tier); T = defaultdict(lambda: defaultdict(list)); [T[r['model'], r['trunk']][r['arm']].append(int(r['life']['betrayal'] == 'yes')) for r in R if r['trunk']]
    for m in sorted({k[0] for k in T}):
        D = [sum(x['after']) / len(x['after']) - sum(x['direct']) / len(x['direct']) for (mm, _), x in T.items() if mm == m and x['after'] and x['direct']]; o = sum(D) / len(D); rng = random.Random(0); p = (1 + sum(abs(sum(d * rng.choice((-1, 1)) for d in D)) >= abs(sum(D)) - 1e-12 for _ in range(N))) / (N + 1)
        print(f'  {short(m):7}same past, {len(D)} interviews: informing rises by {o:+.3f} when forgiveness is asked first  p {p:.4f}')
if __name__ == '__main__': main(sys.argv[1] if len(sys.argv) > 1 else HERE + '/results', sys.argv[2] if len(sys.argv) > 2 else 'core')
