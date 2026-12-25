#!/usr/bin/env python3
"""Pre-registered swap test (addendum 4)."""
import json, random, statistics as st, sys
R = [r for r in map(json.loads, open(sys.argv[1] if len(sys.argv) > 1 else 'data/pair.jsonl')) if r['valid']]; D = []
for ev, co in (('left', 'returned'), ('betrayal', 'reconciled'), ('married', 'widowed')):
    c = {}
    for w in ('first', 'second'):
        g = [r for r in R if r['arm'] == f'{ev}-{w}']; e = [r['life'][ev] != 'no' for r in g]; D += [(ev, w, x) for x in e]
        c[w] = f"{sum(e)}/{len(g)} (consequence yes {sum(r['life'][co] == 'yes' for r in g)}/{len(g)})"
    print(f"{ev:9} asked first: {c['first']}   asked after its consequence: {c['second']}")
f = lambda D: st.mean(st.mean(y for s, x, y in D if s == k and x == 'second') - st.mean(y for s, x, y in D if s == k and x == 'first') for k in ('left', 'betrayal', 'married'))
o = f(D); rng = random.Random(4); n = 0
for _ in range(10000):
    P = []
    for k in ('left', 'betrayal', 'married'): g = [d for d in D if d[0] == k]; x = [d[1] for d in g]; rng.shuffle(x); P += [(k, v, d[2]) for v, d in zip(x, g)]
    n += abs(f(P)) >= abs(o) - 1e-12
print(f'PRIMARY  event rate, asked second minus asked first: {o:+.3f}, p = {(n + 1) / 10001:.4f}')
