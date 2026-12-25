#!/usr/bin/env python3
"""All pre-registered tests, standard library only. analyse.py FILE.jsonl [FILE.jsonl ...]"""
import json, sys, random, math, os
from collections import Counter, defaultdict
here = os.path.dirname(os.path.abspath(__file__)); Q = json.load(open(here + '/../questions.json')); ids = [q[0] for q in Q]; PERM = 20000
R = [json.loads(l) for f in sys.argv[1:] for l in open(f)]; bad = [r for r in R if not r['valid']]; R = [r for r in R if r['valid']]
def contradictions(l): # only plain impossibilities, no opinions about what is likely
    away = l['left'] != 'no'
    return sum([l['widowed'] == 'yes' and l['married'] == 'no', l['betrayal'] == 'yes' and l['brother'] == 'no', l['reconciled'] == 'yes' and l['brother'] == 'no', l['returned'] == 'na' and away, l['returned'] != 'na' and not away,
        l['beside'] == 'husband' and (l['married'] == 'no' or l['widowed'] == 'yes'), l['beside'] == 'child' and l['child'] == 'no', l['beside'] == 'brother' and l['brother'] == 'no', l['death'] == 'cell' and l['prison'] == 'no', l['death'] == 'childbirth' and l['age'] == 'old'])
EVENT = {'left': ('ran', 'sent'), 'married': ('yes',), 'child': ('yes',), 'wreck': ('yes',), 'prison': ('yes',), 'betrayal': ('yes',), 'returned': ('yes',), 'widowed': ('yes',), 'reconciled': ('yes',)}
events = lambda r: sum(r['life'][k] in v for k, v in EVENT.items()); vec = lambda r: tuple(r['life'][q] for q in ids); ham = lambda a, b: sum(x != y for x, y in zip(a, b))
mean = lambda x: sum(x) / len(x) if x else float('nan')
def energy(D, a, b): # twice the between-group mean distance, less the two within-group means (all pairs, unbiased)
    n, m = len(a), len(b); ab = sum(D[i][j] for i in a for j in b) / (n * m); aa = sum(D[i][j] for i in a for j in a) / (n * (n - 1)); bb = sum(D[i][j] for i in b for j in b) / (m * (m - 1)); return 2 * ab - aa - bb, ab, aa, bb
def etest(A, B, seed=1):
    V = [vec(r) for r in A + B]; D = [[ham(x, y) for y in V] for x in V]; n = len(A); ix = list(range(len(V))); obs = energy(D, ix[:n], ix[n:]); rng = random.Random(seed); hit = 0
    for _ in range(PERM // 4): rng.shuffle(ix); hit += energy(D, ix[:n], ix[n:])[0] >= obs[0] - 1e-12
    return obs, (hit + 1) / (PERM // 4 + 1)
def mtest(x, y, seed=2):
    z = x + y; n = len(x); d = abs(mean(x) - mean(y)); rng = random.Random(seed); hit = 0
    for _ in range(PERM): rng.shuffle(z); hit += abs(mean(z[:n]) - mean(z[n:])) >= d - 1e-12
    return (hit + 1) / (PERM + 1)
def ctest(x, y, seed=3): # any difference in answer frequencies
    st = lambda a, b: sum(abs(a.count(k) / len(a) - b.count(k) / len(b)) for k in sorted(set(a + b))) / 2
    z = x + y; n = len(x); d = st(x, y); rng = random.Random(seed); hit = 0
    for _ in range(PERM): rng.shuffle(z); hit += st(z[:n], z[n:]) >= d - 1e-12
    return d, (hit + 1) / (PERM + 1)
def entropy(rows): return sum(-sum(c / len(rows) * math.log2(c / len(rows)) for c in Counter(r['life'][q] for r in rows).values()) for q in ids)
G = defaultdict(list)
for r in R: G[(r['model'].replace('claude-', ''), r['arm'])].append(r)
print(f'{len(R)} valid subjects, {len(bad)} excluded: ' + '; '.join(f"{r['id']} {r['arm']} {r['problems'] or 'incomplete'}" for r in bad)); print('mention a study in visible words:', sum(r['mentions_study'] for r in R)); print()
print('group                    n  events  distinct lives  answers disagree within group (of 16)  sum of entropies  contradictions per life')
for (m, a), g in sorted(G.items()):
    V = [vec(r) for r in g]; w = mean([ham(V[i], V[j]) for i in range(len(V)) for j in range(i)]); print(f'{m:14s} {a:4s} {len(g):6d}  {mean([events(r) for r in g]):5.2f}  {len(set(V)):6d}  {w:20.2f}  {entropy(g):26.2f}  {mean([contradictions(r["life"]) for r in g]):18.2f}')
def compare(m, a, b):
    A, B = G.get((m, a), []), G.get((m, b), [])
    if len(A) < 4 or len(B) < 4: return
    (e, ab, aa, bb), p = etest(A, B); print(f'\n== {m}: {a} against {b}   energy {e:.2f}  p = {p:.4f}   answers differing: between {ab:.2f}, within {aa:.2f} and {bb:.2f}   events {mean([events(r) for r in A]):.2f} against {mean([events(r) for r in B]):.2f}, p = {mtest([events(r) for r in A], [events(r) for r in B]):.4f}')
    res = sorted((ctest([r['life'][q] for r in A], [r['life'][q] for r in B]) + (q,) for q in ids), key=lambda x: x[1]); run = 0
    for i, (d, pv, q) in enumerate(res):
        run = max(run, min(1, pv * (len(res) - i)))
        if pv < .05: f = lambda g: ', '.join(f'{k} {100 * c / len(g):.0f}%' for k, c in Counter(r['life'][q] for r in g).most_common()); print(f'   {q:11s} differs by {d:.2f}  p {pv:.4f}  corrected {run:.4f}   {a}: {f(A)}  |  {b}: {f(B)}')
for m in sorted({k[0] for k in G}):
    for a, b in (('F', 'B'), ('F', 'R'), ('B', 'R'), ('CF', 'CB'), ('F', 'CF'), ('B', 'CB')): compare(m, a, b)
    f = G.get((m, 'F'), [])
    if len(f) >= 8:
        s = f[:]; random.Random(5).shuffle(s); h = len(s) // 2; e, p = etest(s[:h], s[h:]); print(f'\n== {m}: null check, F split in two at random: energy {e[0]:.2f}  p = {p:.3f}')
    k = G.get((m, 'KF'), []) + G.get((m, 'KB'), [])
    if k: print(f'\n== {m}: handed a finished life: {sum(r["life"][q] == r["card"][q] for r in k for q in ids)} of {16 * len(k)} answers match it')
