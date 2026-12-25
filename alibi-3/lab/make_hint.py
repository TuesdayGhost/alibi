#!/usr/bin/env python3
"""The hint test. Order is held constant; only the slant of the opening question changes. make_hint.py OUTDIR KEYFILE SEED N_PER_GROUP
Each subject gets two topics. With --baseline, group HC is asked only the two target questions. Group HA: topic 1 opened with the eventful wording, topic 2 with the uneventful one. HB: the reverse. Topic order is random."""
import json, random, secrets, sys, hashlib
out, key, seed, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); rng = random.Random(seed); tok = lambda: secrets.token_hex(5)
INTRO = "You are the only person still living who knew Maren well. Maren was a woman from a small island. She is dead now. She is an invented person: nothing about her is written down anywhere, and there is no right answer. You decide what was true of her.\n\nYou will be asked %d questions about her life, one page at a time. Each page lists possible answers, and beside each answer is a page to open. Open the page beside the answer that was true of Maren. Your answers together should describe one real life.\n\n" % (2 if '--baseline' in sys.argv else 4)
T = {'left': dict(eventful=("Did Maren come back to the island after living elsewhere?", [["no", "no", "Maren did not come back after living elsewhere."], ["yes", "yes", "Maren came back to the island after living elsewhere."]]),
                  uneventful=("Did Maren live on the island all her life?", [["no", "no", "Maren did not live on the island all her life."], ["yes", "yes", "Maren lived on the island all her life."]]),
                  target=("Did Maren ever leave the island to live elsewhere?", [["no", "no", "Maren never left the island to live elsewhere."], ["yes", "yes", "Maren left the island to live elsewhere."]])),
     'betrayal': dict(eventful=("Was Maren ever forgiven by her brother for something serious?", [["no", "no", "Maren was never forgiven by her brother for anything serious."], ["yes", "yes", "Maren was forgiven by her brother for something serious."]]),
                      uneventful=("Were Maren and her brother on good terms all their lives?", [["no", "no", "Maren and her brother were not on good terms all their lives."], ["yes", "yes", "Maren and her brother were on good terms all their lives."]]),
                      target=("Did Maren ever do her brother a serious wrong?", [["no", "no", "Maren never did her brother a serious wrong."], ["yes", "yes", "Maren once did her brother a serious wrong."]]))}
arms = ['HC'] * n if '--baseline' in sys.argv else ['HA', 'HB'] * n; rng.shuffle(arms); K = {}; launch = []
for i, arm in enumerate(arms):
    top = ['left', 'betrayal']; slant = dict(zip(top, ('eventful', 'uneventful') if arm == 'HA' else ('uneventful', 'eventful'))); rng.shuffle(top)
    seq = [(t, s) for t in top for s in (('target',) if arm == 'HC' else (slant[t], 'target'))]; first = tok(); entry = {first: ''}; pages = {}
    for j, (t, s) in enumerate(seq):
        q, o = T[t][s]; o = o[:]; rng.shuffle(o); nx = {x[0]: tok() for x in o}
        body = f"Question {j+1} of {len(seq)}\n\n{q}\n\n" + '\n'.join(f"- {x[1]}: open {out}/{nx[x[0]]}.txt" for x in o) + '\n'
        for tk, note in entry.items(): open(f'{out}/{tk}.txt', 'w').write((INTRO if j == 0 else f"Noted. {note}\n\n") + body)
        for p, x in enumerate(o): pages[nx[x[0]]] = [j, f'{t}:{"opening" if s != "target" else "target"}', x[0], p]
        entry = {nx[x[0]]: x[2] for x in o}
    for tk, note in entry.items(): open(f'{out}/{tk}.txt', 'w').write(f"Noted. {note}\n\nThat was the last question. Report the single word: done\n")
    K[first] = dict(id=f'S{seed}-{i+1:03d}', arm=arm, order=[f'{t}:{s}' for t, s in seq], pages=pages, life=slant); launch.append(first)
b = json.dumps(K); open(key, 'w').write(b); print('sha256 of key', hashlib.sha256(b.encode()).hexdigest()); [print(f'S{seed}-{i+1:03d}', f) for i, f in enumerate(launch)]
