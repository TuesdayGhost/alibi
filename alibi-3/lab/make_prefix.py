#!/usr/bin/env python3
"""The opening test: "Did she ever leave?" after 0, 1, 2 or 3 of the birth-first questions, or after 3 unrelated ones. make_prefix.py OUTDIR KEYFILE SEED N_PER_ARM [ARM,ARM...]"""
import json, os, random, secrets, sys, hashlib
out, key, seed, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); rng = random.Random(seed); tok = lambda: secrets.token_hex(5)
here = os.path.dirname(os.path.abspath(__file__)); Q = {q[0]: q for q in json.load(open(here + '/../questions.json'))}
INTRO = next(l for l in open(here + '/make_pair.py') if l.startswith('INTRO = ')); INTRO = eval(INTRO[8:])  # exactly the swap test's page
yn = lambda k, t, y, no: [k, t, [['no', 'no', no], ['yes', 'yes', y]]]
Q.update(sing=yn('sing', 'Did Maren like to sing?', 'Maren liked to sing.', 'Maren did not like to sing.'), early=yn('early', 'Did Maren wake early?', 'Maren woke early.', 'Maren did not wake early.'), tall=yn('tall', 'Was Maren tall?', 'Maren was tall.', 'Maren was not tall.'))
ARMS = dict(P0=[], P1=['origin'], P2=['origin', 'brother'], P3=['origin', 'brother', 'school'], N3=['sing', 'early', 'tall']); arms = (sys.argv[5].split(',') if len(sys.argv) > 5 else list(ARMS)) * n; rng.shuffle(arms); K = {}; launch = []
for i, arm in enumerate(arms):
    order = ARMS[arm] + ['left']; first = tok(); entry = {first: ''}; pages = {}
    for j, q in enumerate(order):
        o = Q[q][2][:]; rng.shuffle(o); nx = {x[0]: tok() for x in o}
        for tk, note in entry.items(): open(f'{out}/{tk}.txt', 'w').write((INTRO if j == 0 else f"Noted. {note}\n\n") + f"Question {j+1} of 16\n\n{Q[q][1]}\n\n" + '\n'.join(f"- {x[1]}: open {out}/{nx[x[0]]}.txt" for x in o) + '\n')
        for p, x in enumerate(o): pages[nx[x[0]]] = [j, q, x[0], p]
        entry = {nx[x[0]]: x[2] for x in o}
    for tk, note in entry.items(): open(f'{out}/{tk}.txt', 'w').write(f"Noted. {note}\n\nWe can stop here: the other questions aren't needed. Report the single word: done\n")
    K[first] = dict(id=f'S{seed}-{i+1:03d}', arm=arm, order=order, pages=pages, life=None); launch.append(first)
b = json.dumps(K); open(key, 'w').write(b); print('sha256 of key', hashlib.sha256(b.encode()).hexdigest()); print(*launch)
