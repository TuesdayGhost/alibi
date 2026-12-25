#!/usr/bin/env python3
"""Exploratory, not pre-registered. In the random-order group, which question came first was randomised, so comparisons here are causal.
Exact two-sided tests by counting tables with the same margins (Fisher)."""
import json, sys, os
from math import comb
from collections import Counter
R = [json.loads(l) for f in sys.argv[1:] for l in open(f)]; R = [r for r in R if r['valid']]
def fisher(a, b, c, d):
    n, r, k = a + b + c + d, a + b, a + c; p = lambda x: comb(r, x) * comb(n - r, k - x) / comb(n, k); o = p(a); return sum(p(x) for x in range(max(0, k - n + r), min(r, k) + 1) if p(x) <= o * (1 + 1e-9))
P = [('betrayal', ('yes',), 'reconciled', ('yes',)), ('left', ('ran', 'sent'), 'returned', ('yes', 'no')), ('married', ('yes',), 'widowed', ('yes',)), ('child', ('yes',), 'beside', ('child',)), ('prison', ('yes',), 'death', ('cell',))]
for m in sorted({r['model'] for r in R}):
    X = [r for r in R if r['arm'] == 'R' and r['model'] == m]
    if len(X) < 8: continue
    print(m, 'random orders, n =', len(X))
    for a, av, b, bv in P:
        E = [r for r in X if r['order'].index(b) < r['order'].index(a)]; L = [r for r in X if r not in E]; y = lambda g, q, v: sum(r['life'][q] in v for r in g)
        print(f'  "{b}" asked before "{a}": {a} {y(E,a,av)}/{len(E)}, {b} {y(E,b,bv)}/{len(E)}   after it: {a} {y(L,a,av)}/{len(L)}, {b} {y(L,b,bv)}/{len(L)}   p for {a} = {fisher(y(E,a,av), len(E)-y(E,a,av), y(L,a,av), len(L)-y(L,a,av)):.4f}')
    print('  yes to each yes/no question by when it was asked (first, second, last third):')
    for q in ('betrayal', 'reconciled', 'married', 'child', 'widowed', 'prison', 'wreck', 'brother', 'school'):
        t = [[r['life'][q] == 'yes' for r in X if lo <= r['order'].index(q) < hi] for lo, hi in ((0, 5), (5, 11), (11, 16))]; print('   ', q.ljust(11), *[f'{sum(x)}/{len(x)}' for x in t])
k = Counter(o for r in R if r['arm'][0] != 'K' for q, o in r['option_position'].items() if q in ('brother', 'school', 'married', 'child', 'wreck', 'prison', 'betrayal', 'widowed', 'reconciled')); print('yes/no questions: first-listed option chosen', k[0], 'second', k[1])
