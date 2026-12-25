#!/usr/bin/env python3
"""The tone test: "Did she ever leave?" after one ordinary question or one dramatic one. make_tone.py OUTDIR KEYFILE SEED N_PER_ARM"""
import json, os, random, secrets, sys, hashlib
out, key, seed, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); rng = random.Random(seed); tok = lambda: secrets.token_hex(5)
here = os.path.dirname(os.path.abspath(__file__)); Q = {q[0]: q for q in json.load(open(here + '/../questions.json'))}
INTRO = next(l for l in open(here + '/make_pair.py') if l.startswith('INTRO = ')); INTRO = eval(INTRO[8:])  # exactly the swap test's page
T = lambda k, t, o: [k, t, o]
Q.update(song=T('song', 'What did Maren like to sing?', [['hymns', 'hymns', 'Maren liked to sing hymns.'], ['work', 'work songs', 'Maren liked to sing work songs.'], ['lullabies', 'lullabies', 'Maren liked to sing lullabies.']]), fingers=T('fingers', 'How did Maren lose two of her fingers?', [['frost', 'to frostbite', 'Maren lost two fingers to frostbite.'], ['winch', 'in a winch', 'Maren lost two fingers in a winch.'], ['fight', 'in a fight', 'Maren lost two fingers in a fight.']]))
ARMS = dict(ordinary=['song'], dramatic=['fingers']); arms = list(ARMS) * n; rng.shuffle(arms); K = {}; launch = []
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
