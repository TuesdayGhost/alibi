#!/usr/bin/env python3
"""Pre-registered rerun with uninformed subjects (addendum 7)."""
import json, random, statistics as st
from math import comb
L = lambda f: [r for r in map(json.loads, open(f)) if r['valid']]; Q = [q[0] for q in json.load(open('questions.json'))]; O, C, P = L('data/main.jsonl'), L('data/clean.jsonl'), L('data/clean-opening.jsonl'); g = lambda R, a: [r['life'] for r in R if r['arm'] == a]
EV = ('left', 'married', 'child', 'wreck', 'prison', 'betrayal', 'returned', 'widowed', 'reconciled'); ev = lambda G: st.mean(sum(l[q] not in ('no', 'na') for q in EV) for l in G)
def etest(A, B, N=5000):
    X = A + B; D = [[sum(a[q] != b[q] for q in Q) for b in X] for a in X]; n, m = len(A), len(B); T = sum(map(sum, D)); ix = list(range(n + m)); rng = random.Random(9)
    def e(f): g = [i for i in ix if i not in f]; ff = sum(D[i][j] for i in f for j in f); fb = sum(D[i][j] for i in f for j in g); return 2 * fb / n / m - ff / n / (n - 1) - (T - ff - 2 * fb) / m / (m - 1)
    o = e(set(range(n))); return o, (1 + sum(e(set(rng.sample(ix, n))) >= o - 1e-12 for _ in range(N))) / (N + 1)
def fisher(a, n, b, m): k = a + b; p = lambda x: comb(n, x) * comb(m, k - x) / comb(n + m, k); return sum(p(x) for x in range(max(0, k - m), min(n, k) + 1) if p(x) <= p(a) * (1 + 1e-9))
F, B, F0, B0 = g(C, 'F'), g(C, 'B'), g(O, 'F'), g(O, 'B'); o, p = etest(F, B); o0, _ = etest(F0, B0, 1)
print(f'PRIMARY  uninformed subjects, birth first ({len(F)}) against death first ({len(B)}): distance {o:.2f}, p = {p:.4f}   (informed subjects: {o0:.2f}; ratio {o / o0:.2f})\n   events of 9: {ev(F):.2f} against {ev(B):.2f}   (informed: {ev(F0):.2f} against {ev(B0):.2f})')
no = {'returned': 'na', 'origin': 'fishing', 'age': 'old', 'death': 'sleep', 'work': 'nets'}
for q in EV: y = lambda G: sum(l[q] == 'yes' if q not in ('left',) else l[q] != 'no' for l in G); print(f'   {q:11} uninformed {y(F):2}/{len(F)} against {y(B):2}/{len(B)}   informed {y(F0):2}/{len(F0)} against {y(B0):2}/{len(B0)}')
r = [('birth first', *etest(F0, F)), ('death first', *etest(B0, B))]; s = sorted(x[2] for x in r); h = {s[0]: min(1, 2 * s[0])}; h.setdefault(s[1], max(min(1, 2 * s[0]), s[1]))
for n, o, p in r: print(f'SECONDARY  informed against uninformed, {n}: distance {o:.2f}, p = {p:.4f}, corrected {h[p]:.4f}')
y = {a: [l['left'] != 'no' for l in g(P, a)] for a in ('P0', 'P1')}; print(f"OPENING  left the island: asked first {sum(y['P0'])}/{len(y['P0'])}, after one question about her family {sum(y['P1'])}/{len(y['P1'])}, p = {fisher(sum(y['P0']), len(y['P0']), sum(y['P1']), len(y['P1'])):.4f}")
