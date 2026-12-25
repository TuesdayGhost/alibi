#!/usr/bin/env python3
"""Pre-registered tone test (addendum 6)."""
import json
from collections import Counter
from math import comb
R = [r for r in map(json.loads, open('data/tone.jsonl')) if r['valid']]; G = {a: [r['life'] for r in R if r['arm'] == a] for a in ('ordinary', 'dramatic')}; y = {a: sum(l['left'] != 'no' for l in G[a]) for a in G}
for a in G: print(f"{a:9} opening: left the island {y[a]}/{len(G[a])}   " + str(dict(Counter((list(l.values())[0], l['left']) for l in G[a]))))
a, n, b, m = y['ordinary'], len(G['ordinary']), y['dramatic'], len(G['dramatic']); k = a + b; P = lambda x: comb(n, x) * comb(m, k - x) / comb(n + m, k)
print(f"TEST  two-sided Fisher p = {sum(P(x) for x in range(max(0, k - m), min(n, k) + 1) if P(x) <= P(a) * (1 + 1e-9)):.5f}")
