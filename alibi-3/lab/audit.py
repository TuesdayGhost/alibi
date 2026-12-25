#!/usr/bin/env python3
"""What could each subject read? audit.py RAWDIR KEY.json...   Needs the raw records, so it can only be run where the subjects ran."""
import json, glob, os, re, sys
from collections import Counter
raw, K = sys.argv[1], {}; [K.update(json.load(open(k))) for k in sys.argv[2:]]
STUDY = r'question order|apparent identity|blinded|control group|experiment|hypothes|Alibi|LLM-generated|language model'
patron, words, folder, extra, n = Counter(), Counter(), Counter(), Counter(), 0
for f in glob.glob(raw + '/agent-*.jsonl'):
    L = [json.loads(l) for l in open(f)]; t = ''.join(json.dumps(d) for d in L); first = re.search(r'/q/(\w{10})\.txt', t)
    if not first or first[1] not in K: continue
    n += 1; seen = ''
    for d in L:
        if d.get('type') == 'assistant': continue
        a = d.get('attachment') or {}; seen += json.dumps(a or d.get('message') or '')
        if a.get('type') == 'queued_command': p = a['prompt'] if isinstance(a['prompt'], str) else json.dumps(a['prompt']); patron[p if len(p) < 40 else f'a message of {len(p)} characters' + (' describing the study' if re.search(STUDY, p) else '')] += 1
        if a.get('type') == 'environment': folder['named after the project' if 'alibi' in a['snapshot']['workingDirectory'] else 'neutral'] += 1
        if a.get('type') == 'mcp_instructions_delta': extra['unrelated connector instructions'] += 1
    words.update(set(m.group(0) for m in re.finditer(STUDY, seen)))
print(f'{n} subjects\n  patron message seen: {dict(patron)}\n  working folder: {dict(folder)}\n  study words anywhere in what they read (subjects): {dict(words) or "none"}\n  also received: {dict(extra) or "nothing else"}')
