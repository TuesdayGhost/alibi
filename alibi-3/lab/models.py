#!/usr/bin/env python3
"""Registered replication on two other models: birth-first against death-first."""
import json, random, statistics as st
from collections import Counter, defaultdict
Q = [q[0] for q in json.load(open('questions.json'))]; EV = {'left', 'married', 'child', 'wreck', 'prison', 'betrayal', 'returned', 'widowed', 'reconciled'}
R = [r for f in ('data/main.jsonl', 'data/models.jsonl') for r in map(json.loads, open(f)) if r['valid'] and r['arm'] in 'FB']; G = defaultdict(list)
for r in R: G[r['model'], r['arm']].append(r['life'])
d = lambda a, b: sum(a[q] != b[q] for q in Q)
def energy(D, f, b): m = lambda x, y: sum(D[i][j] for i in x for j in y); return 2 * m(f, b) / len(f) / len(b) - m(f, f) / len(f) / (len(f) - 1) - m(b, b) / len(b) / (len(b) - 1)
for m in sorted({k[0] for k in G}):
    F, B = G[m, 'F'], G[m, 'B']; X = F + B; D = [[d(a, b) for b in X] for a in X]; ix = list(range(len(X))); o = energy(D, ix[:len(F)], ix[len(F):]); rng = random.Random(5); n = 0
    for _ in range(5000): rng.shuffle(ix); n += energy(D, ix[:len(F)], ix[len(F):]) >= o - 1e-12
    e = lambda L: st.mean(sum(l[q] not in ('no', 'na') for q in EV) for l in L)
    print(f"{m}  F {len(F)}, B {len(B)}  energy {o:.2f}, p = {(n + 1) / 5001:.4f}  events F {e(F):.2f}, B {e(B):.2f}")
    for q in Q:
        a, b = Counter(l[q] for l in F), Counter(l[q] for l in B)
        if sum(abs(a[k] / len(F) - b[k] / len(B)) for k in a | b) / 2 >= .3: print(f"    {q:11} F {dict(a)}   B {dict(b)}")
