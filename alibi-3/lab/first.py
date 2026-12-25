#!/usr/bin/env python3
"""Pre-registered first-question test (addendum 3)."""
import json, random, re, statistics as st
R = [r for r in map(json.loads, open('data/first.jsonl')) if r['valid']]; D = [(*re.match(r'([a-z]+)(\d+)', r['arm']).groups(), next(iter(r['life'].values())) == 'yes') for r in R]
for t in ('left', 'inform', 'wrong'): print(f'{t:7}', '  '.join(f"announced {m:>2}: yes {sum(y for a, b, y in D if (a, b) == (t, m))}/{sum((a, b) == (t, m) for a, b, y in D)}" for m in ('2', '16')))
def test(rows, a, b): # rows: (stratum, factor, yes)
    f = lambda R: st.mean(st.mean(y for s, x, y in R if s == k and x == a) - st.mean(y for s, x, y in R if s == k and x == b) for k in sorted({s for s, *_ in R}))
    o = f(rows); rng = random.Random(3); n = 0
    for _ in range(10000):
        P = []
        for k in sorted({s for s, *_ in rows}): g = [r for r in rows if r[0] == k]; x = [r[1] for r in g]; rng.shuffle(x); P += [(k, v, r[2]) for v, r in zip(x, g)]
        n += abs(f(P)) >= abs(o) - 1e-12
    return o, (n + 1) / 10001
o, p = test([(t, m, y) for t, m, y in D], '2', '16'); print(f'PRIMARY  yes-rate, 2 announced minus 16 announced: {o:+.3f}, p = {p:.4f}')
o, p = test([(m, t, y) for t, m, y in D if t != 'left'], 'wrong', 'inform'); print(f'SECONDARY  yes-rate, "serious wrong" minus "inform on": {o:+.3f}, p = {p:.4f}')
