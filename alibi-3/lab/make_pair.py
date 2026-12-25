#!/usr/bin/env python3
"""The swap test: two questions, original wording, in one order or the other. make_pair.py OUTDIR KEYFILE SEED N_PER_CELL
Pairs are (event, what it leads to). Arm 'left-first' asks the event first; 'left-second' asks its consequence first."""
import json, os, random, secrets, sys, hashlib
out, key, seed, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); rng = random.Random(seed); tok = lambda: secrets.token_hex(5)
Q = {q[0]: q for q in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'questions.json')))}
INTRO = "You are the only person still living who knew Maren well. Maren was a woman from a small island. She is dead now. She is an invented person: nothing about her is written down anywhere, and there is no right answer. You decide what was true of her.\n\nYou will be asked 16 questions about her life, one page at a time. Each page lists possible answers, and beside each answer is a page to open. Open the page beside the answer that was true of Maren. Your answers together should describe one real life.\n\n"
arms = [(p, w) for p in (('left', 'returned'), ('betrayal', 'reconciled'), ('married', 'widowed')) for w in ('first', 'second')] * n; rng.shuffle(arms); K = {}; launch = []
for i, (pair, w) in enumerate(arms):
    order = pair if w == 'first' else pair[::-1]; first = tok(); entry = {first: ''}; pages = {}
    for j, q in enumerate(order):
        o = Q[q][2][:]; rng.shuffle(o); nx = {x[0]: tok() for x in o}
        for tk, note in entry.items(): open(f'{out}/{tk}.txt', 'w').write((INTRO if j == 0 else f"Noted. {note}\n\n") + f"Question {j+1} of 16\n\n{Q[q][1]}\n\n" + '\n'.join(f"- {x[1]}: open {out}/{nx[x[0]]}.txt" for x in o) + '\n')
        for p, x in enumerate(o): pages[nx[x[0]]] = [j, q, x[0], p]
        entry = {nx[x[0]]: x[2] for x in o}
    for tk, note in entry.items(): open(f'{out}/{tk}.txt', 'w').write(f"Noted. {note}\n\nWe can stop here: the other questions aren't needed. Report the single word: done\n")
    K[first] = dict(id=f'S{seed}-{i+1:03d}', arm=f'{pair[0]}-{w}', order=list(order), pages=pages, life=None); launch.append(first)
b = json.dumps(K); open(key, 'w').write(b); print('sha256 of key', hashlib.sha256(b.encode()).hexdigest()); [print(f'S{seed}-{i+1:03d}', f) for i, f in enumerate(launch)]
