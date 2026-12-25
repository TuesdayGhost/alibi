#!/usr/bin/env python3
"""Readers of one written life, and blind evaluators (addendum 1)."""
import json, random, itertools, statistics as st
from collections import Counter
L = lambda f: [json.loads(x) for x in open(f)]
R = [r for r in L('data/readers.jsonl') if r['valid']]; Q = json.load(open('questions.json')); C = {k: v.split() for k, v in json.load(open('data/coding.json')).items()}
print('READERS. Disagreement between two readers of the same written life, by what the coder said about the question')
tot = {k: [0, 0] for k in 'SON'}
for w in 'W1 W2 W3 W4'.split():
    g = [r for r in R if r['arm'][:2] == w]
    for i, q in enumerate(Q):
        for a, b in itertools.combinations(g, 2): t = tot[C[w][i]]; t[0] += a['life'][q[0]] != b['life'][q[0]]; t[1] += 1
for k, n in (('S', 'settled by the text'), ('O', 'left open'), ('N', 'no listed answer fits')): print(f'  {n}: {tot[k][0]}/{tot[k][1]} pairs differ')
def stat(lab):
    d = []; 
    for w in 'W1 W2 W3 W4'.split():
        g = [(r, x) for r, x in zip(R, lab) if r['arm'][:2] == w]
        for i, q in enumerate(Q):
            if C[w][i] == 'S': continue
            f = [[r['life'][q[0]] for r, x in g if x == s] for s in 'FB']
            d.append(sum(abs(f[0].count(o) / len(f[0]) - f[1].count(o) / len(f[1])) for o in sorted(set(f[0] + f[1]))) / 2)
    return st.mean(d)
lab = [r['arm'][2] for r in R]; obs = stat(lab); rng = random.Random(1); n = 0
for _ in range(4000):
    p = lab[:]
    for w in 'W1 W2 W3 W4'.split(): ix = [i for i, r in enumerate(R) if r['arm'][:2] == w]; v = [lab[i] for i in ix]; rng.shuffle(v); [p.__setitem__(i, x) for i, x in zip(ix, v)]
    n += stat(p) >= obs - 1e-12
print(f'  Order effect on questions not settled: mean difference {obs:.3f}, permutation p = {(n + 1) / 4001:.4f}')
for q in Q:
    a, b = (Counter(r['life'][q[0]] for r in R if r['arm'][2] == s) for s in 'FB')
    if a != b: print(f'    {q[0]:11} F {dict(a)}  B {dict(b)}')
E = json.load(open('data/evaluations.json')); arm = {r['id']: r['arm'] for r in L('data/main.jsonl')}; A = [arm[i] for i in E['portrait_ids']]
print('\nBLIND EVALUATORS. Mean ratings 1-7 of portraits from birth-first (F) and death-first (B) interviews; two-sided permutation p')
def perm(x, a):
    m = lambda a: st.mean(v for v, s in zip(x, a) if s == 'B') - st.mean(v for v, s in zip(x, a) if s == 'F')
    o = m(a); rng = random.Random(2); k = 0; b = a[:]
    for _ in range(4000): rng.shuffle(b); k += abs(m(b)) >= abs(o) - 1e-12
    return (k + 1) / 4001
for mod, rows in E['ratings'].items():
    print(' ', mod)
    for j, n in enumerate(('guilt', 'restlessness', 'contentment', 'warmth')):
        x = [int(r[j + 1]) for r in rows]; print(f"    {n:13} F {st.mean(v for v, s in zip(x, A) if s == 'F'):.2f}  B {st.mean(v for v, s in zip(x, A) if s == 'B'):.2f}  p = {perm(x, A):.4f}")
    print('    guessed the interview:', sum((r[5] == 'b') == (s == 'F') for r, s in zip(rows, A)), 'of 40 correct')
