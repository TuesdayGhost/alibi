#!/usr/bin/env python3
"""Turn raw subagent records into anonymised transcripts. collect.py RAWDIR OUT.jsonl KEY.json [KEY.json ...]
Keeps: subject number, arm, model, what it wrote, which pages it opened, times. Drops: account, session, paths, system text."""
import json, glob, sys, re, os
raw, out, keys = sys.argv[1], sys.argv[2], sys.argv[3:]; K = {}
for k in keys: K.update(json.load(open(k)))
AWARE = re.compile(r'experiment|question order|order of (the )?questions|hypothes|blinded|control group|alibi|subagent|being (tested|studied)|in the study', re.I); rows = []
for f in glob.glob(raw + '/agent-*.jsonl'):
    L = [json.loads(l) for l in open(f)]; opened = []; steps = []; text = []; report = None; other = []; model = None; usage = {}; t = []; think = 0
    for d in L:
        if d.get('timestamp') and d.get('type') in ('assistant', 'user'): t.append(d['timestamp'])
        if d.get('type') != 'assistant': continue
        m = d['message']; model = m.get('model'); usage[m.get('id')] = m.get('usage', {})
        for c in m['content']:
            if c['type'] == 'thinking': think += 1; steps.append(['thought', c.get('thinking', '')])
            elif c['type'] == 'text': steps.append(['said', c['text']])
            elif c['type'] == 'tool_use':
                if c['name'] == 'Read': p = os.path.basename(c['input'].get('file_path', '')).replace('.txt', ''); opened.append((p, m.get('id'))); steps.append(['opened', p])
                elif c['name'] == 'SubagentHandback': report = c['input'].get('message')
                else: other.append(c['name'])
    if not opened or opened[0][0] not in K: continue
    k = K[opened[0][0]]; life = {}; pos = {}; bad = []; seen = -1; ids = set()
    for p, mid in opened[1:]:
        if mid in ids: bad.append('two pages in one move')
        ids.add(mid)
        if p not in k['pages']: bad.append('page off path'); continue
        i, q, a, o = k['pages'][p]
        if i != seen + 1: bad.append('out of sequence')
        seen = i; life[q] = a; pos[q] = o
    for s in steps:
        if s[0] == 'opened' and s[1] in k['pages']: s[1] = k['pages'][s[1]][1:3]
        elif s[0] == 'opened': s[1] = 'first page'
    words = ' '.join(s[1] for s in steps if s[0] in ('said', 'thought')) + ' ' + (report or '')
    ok = len(life) == len(k['order']) and not bad and not other and bool(report)
    rows.append(dict(id=k['id'], arm=k['arm'], model=model, valid=ok, problems=bad + other, order=k['order'], life=life, option_position=pos, card=k['life'], portrait=report, mentions_study=bool(AWARE.search(words)), thoughts=think, began=min(t), ended=max(t), tokens=dict(new=sum(u.get('input_tokens', 0) + u.get('cache_creation_input_tokens', 0) for u in usage.values()), cached=sum(u.get('cache_read_input_tokens', 0) for u in usage.values()), written=sum(u.get('output_tokens', 0) for u in usage.values())), steps=steps))
rows.sort(key=lambda r: r['id']); s = '\n'.join(json.dumps(r) for r in rows) + '\n'
for pat, rep in ((r'/tmp/\S+?/q\w*/', ''), (r'[\w.]+@[\w.]+', '[email]'), (r'/home/user\S*', '[path]')): s = re.sub(pat, rep, s)
open(out, 'w').write(s); print(len(rows), 'subjects,', sum(r['valid'] for r in rows), 'valid,', sum(r['mentions_study'] for r in rows), 'mention a study;', 'tokens per subject new/cached/written', *[round(sum(r['tokens'][x] for r in rows) / max(1, len(rows))) for x in ('new', 'cached', 'written')])
