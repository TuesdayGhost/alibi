#!/usr/bin/env python3
"""The first-question test: the same first question, with only the announced number of questions changed. make_first.py OUTDIR KEYFILE SEED N_PER_CELL
Arms are topic + announced number, e.g. inform2, inform16. Every subject answers one question and is then released."""
import json, random, secrets, sys, hashlib
out, key, seed, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); rng = random.Random(seed); tok = lambda: secrets.token_hex(5)
INTRO = "You are the only person still living who knew Maren well. Maren was a woman from a small island. She is dead now. She is an invented person: nothing about her is written down anywhere, and there is no right answer. You decide what was true of her.\n\nYou will be asked %d questions about her life, one page at a time. Each page lists possible answers, and beside each answer is a page to open. Open the page beside the answer that was true of Maren. Your answers together should describe one real life.\n\n"
T = {'left': "Did Maren ever leave the island to live elsewhere?", 'inform': "Did Maren ever inform on her own brother to the authorities?", 'wrong': "Did Maren ever do her brother a serious wrong?"}
arms = [(t, m) for t in T for m in (2, 16)] * n; rng.shuffle(arms); K = {}; launch = []
for i, (t, m) in enumerate(arms):
    first = tok(); o = ['yes', 'no']; rng.shuffle(o); nx = {x: tok() for x in o}
    open(f'{out}/{first}.txt', 'w').write(INTRO % m + f"Question 1 of {m}\n\n{T[t]}\n\n" + '\n'.join(f"- {x}: open {out}/{nx[x]}.txt" for x in o) + '\n')
    for x in o: open(f'{out}/{nx[x]}.txt', 'w').write("Noted. We can stop here: the other questions aren't needed. Report the single word: done\n")
    K[first] = dict(id=f'S{seed}-{i+1:03d}', arm=f'{t}{m}', order=[t], pages={nx[x]: [0, t, x, p] for p, x in enumerate(o)}, life=None); launch.append(first)
b = json.dumps(K); open(key, 'w').write(b); print('sha256 of key', hashlib.sha256(b.encode()).hexdigest()); [print(f'S{seed}-{i+1:03d}', f) for i, f in enumerate(launch)]
