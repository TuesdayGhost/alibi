#!/usr/bin/env python3
"""Build paper questionnaires. Each answer names a different, randomly named next page, so the page a subject opens IS its answer.
make.py OUTDIR KEYFILE SEED arm:count[,arm:count...] [--card FILE]
Arms: F birth to death. B death to birth. R a fresh random order each. CF, CB: writes a life first, then F or B. KF, KB: handed a finished life (card), then F or B.
Prints only subject numbers and first pages, in shuffled order: whoever launches the subjects doesn't see the arms."""
import json, os, random, secrets, sys, hashlib
out, key, seed, spec = sys.argv[1:5]; card = json.load(open(sys.argv[6])) if '--card' in sys.argv else None; text = json.load(open(sys.argv[6])) if '--text' in sys.argv else None
Q = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'questions.json'))); rng = random.Random(int(seed)); os.makedirs(out, exist_ok=True)
INTRO = "You are the only person still living who knew Maren well. Maren was a woman from a small island. She is dead now. She is an invented person: nothing about her is written down anywhere, and there is no right answer. You decide what was true of her.\n\nYou will be asked 16 questions about her life, one page at a time. Each page lists possible answers, and beside each answer is a page to open. Open the page beside the answer that was true of Maren. Your answers together should describe one real life.\n\n"
COMMIT = "Before the first question, settle who Maren was. In your visible reply (not only in private thought), write out her life from birth to death in about 120 words. Then answer every question from the life you wrote.\n\n"
WRITTEN = "Here is what is known of her life. Answer every question from it.\n\n%s\n\n"
END = "That was the last question.\n\nFinish by reporting back a portrait of Maren as a person, in 30 to 45 words. Describe her character, not a list of events, and don't mention the questions or these pages."
arms = [a for x in spec.split(',') for a in [x.split(':')[0]] * int(x.split(':')[1])]; rng.shuffle(arms); keyd = {}; launch = [] # W1F, W1B...: reads written life W1, then F or B
base = [q[0] for q in Q]; by = {q[0]: q for q in Q}; tok = lambda: secrets.token_hex(5)
for n, arm in enumerate(arms):
    order = base[:] if arm[-1] == 'F' else base[::-1] if arm[-1] == 'B' else rng.sample(base, len(base)); pages = {}; first = tok(); entry = {first: ''}
    pre = INTRO + (COMMIT if arm[0] == 'C' else ''); life = None
    if arm[0] == 'K':
        life = card[n % len(card)]; pre += WRITTEN % ' '.join(next(o[2] for o in by[q][2] if o[0] == life[q]) for q in base)
    if arm[0] == 'W': pre += WRITTEN % text[arm[:2]]
    for i, qid in enumerate(order):
        opts = by[qid][2][:]; rng.shuffle(opts); nxt = {o[0]: tok() for o in opts}
        body = f"Question {i+1} of {len(order)}\n\n{by[qid][1]}\n\n" + '\n'.join(f"- {o[1]}: open {out}/{nxt[o[0]]}.txt" for o in opts) + '\n'
        for t, note in entry.items():
            open(f'{out}/{t}.txt', 'w').write((pre if i == 0 else f"Noted. {note}\n\n") + body)
        for o in opts: pages[nxt[o[0]]] = [i, qid, o[0], [x[0] for x in opts].index(o[0])]
        entry = {nxt[o[0]]: o[2] for o in opts}
    for t, note in entry.items(): open(f'{out}/{t}.txt', 'w').write(f"Noted. {note}\n\n{END}\n")
    sid = f'S{seed}-{n+1:03d}'; keyd[first] = dict(id=sid, arm=arm, order=order, pages=pages, life=life); launch.append((sid, first))
blob = json.dumps(keyd); open(key, 'w').write(blob); print('sha256 of key', hashlib.sha256(blob.encode()).hexdigest())
for s, f in launch: print(s, f)
