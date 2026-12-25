#!/usr/bin/env python3
"""Pre-registered hint test (addendum 1)."""
import json, sys
from math import comb
R = [r for r in map(json.loads, open(sys.argv[1])) if r['valid']]
def one(a, n, b, m): return sum(comb(n, x) * comb(m, a + b - x) for x in range(a, min(n, a + b) + 1) if 0 <= a + b - x <= m) / comb(n + m, a + b)
for t, w in (('left', 'she left the island'), ('betrayal', 'she did her brother a serious wrong')):
    g = {s: [r for r in R if r['card'][t] == s] for s in ('eventful', 'uneventful')}; y = {s: sum(r['life'][t + ':target'] == 'yes' for r in g[s]) for s in g}
    print(f"{w}: after the eventful opening {y['eventful']}/{len(g['eventful'])}, after the uneventful opening {y['uneventful']}/{len(g['uneventful'])}, one-sided p = {one(y['eventful'], len(g['eventful']), y['uneventful'], len(g['uneventful'])):.6f}")
    for s in g: print(f"   {s} opening answered yes {sum(r['life'][t + ':opening'] == 'yes' for r in g[s])}/{len(g[s])}")
