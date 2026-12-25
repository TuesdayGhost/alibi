#!/usr/bin/env python3
"""Pre-registered opening test (addendum 5)."""
import json
from collections import Counter
from math import comb
R = [r for r in map(json.loads, open('data/prefix.jsonl')) if r['valid']]; G = {a: [r['life'] for r in R if r['arm'] == a] for a in ('P0', 'P1', 'P2', 'P3', 'N3')}; N = dict(P0='nothing before it', P1='origin', P2='origin, brother', P3='origin, brother, school', N3='three unrelated questions')
y = {a: sum(l['left'] != 'no' for l in G[a]) for a in G}
for a in G: print(f"{N[a]:26} left the island {y[a]:2}/{len(G[a])}   earlier answers: " + '; '.join(f"{q} {dict(Counter(l[q] for l in G[a]).most_common())}" for q in (G[a][0] if G[a] else {}) if q != 'left'))
def fisher(a, n, b, m):
    k = a + b; P = lambda x: comb(n, x) * comb(m, k - x) / comb(n + m, k); o = P(a); return sum(P(x) for x in range(max(0, k - m), min(n, k) + 1) if P(x) <= o * (1 + 1e-9))
p = [fisher(y[a], len(G[a]), y[b], len(G[b])) for a, b in (('P0', 'P3'), ('N3', 'P3'))]
h = sorted(range(2), key=lambda i: p[i]); c = [0, 0]; c[h[0]] = min(1, 2 * p[h[0]]); c[h[1]] = max(c[h[0]], p[h[1]])
print(f'TEST 1  cold against the birth-first opening: p = {p[0]:.5f}, corrected {c[0]:.5f}\nTEST 2  unrelated opening against the birth-first opening: p = {p[1]:.5f}, corrected {c[1]:.5f}')
