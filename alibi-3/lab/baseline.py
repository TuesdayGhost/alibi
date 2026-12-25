#!/usr/bin/env python3
"""Pre-registered baseline (addendum 2): the hint-test questions with no opening question before them."""
import json
from math import comb
L = lambda f: [r for r in map(json.loads, open(f)) if r['valid']]; B, H = L('data/baseline.jsonl'), L('data/hint.jsonl'); yes = lambda R, t: [r['life'][t + ':target'] != 'no' for r in R]
def fisher(a, n, b, m): # chance that the second group has this many or more, given the total
    k = a + b; return sum(comb(m, x) * comb(n, k - x) for x in range(b, min(k, m) + 1) if k - x <= n) / comb(n + m, k)
for t in ('left', 'betrayal'):
    b, h = yes(B, t), yes(H, t); print(f'{t}: no opening question {sum(b)}/{len(b)}, after an opening question {sum(h)}/{len(h)}, one-sided p = {fisher(sum(b), len(b), sum(h), len(h)):.6f}')
    for i, n in enumerate(('first', 'second')): g = [y for r, y in zip(B, b) if r['order'][i] == t + ':target']; print(f'   asked {n}: {sum(g)}/{len(g)}')
