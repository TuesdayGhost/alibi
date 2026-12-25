/* Alibi II core. A world is a finite set of possible lives. A question is a way of cutting the remaining lives into groups.
   A respondent is a rule for choosing a group. Nothing else is assumed. No dependencies. */
(function (root) {
  const rng = seed => { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };

  /* ---- One invented world: a woman called Maren, born on an island ---- */
  // when: 0 childhood, 1 youth, 2 middle years, 3 later, 4 ending
  const FACTS = [
    { id: 'origin', when: 0, ask: 'What was she born to?', a: ['a fishing family', 'a landed family', 'nobody who said so'] },
    { id: 'brother', when: 0, ask: 'Did she have a brother?', a: ['no brother', 'a brother'] },
    { id: 'school', when: 0, ask: 'Did she go to school?', a: ['no schooling', 'schooling'] },
    { id: 'left', when: 1, ask: 'Did she leave the island?', a: ['never left', 'ran away', 'was sent away'] },
    { id: 'work', when: 1, ask: 'What was her work?', a: ['the nets', 'a house in service', 'teaching', 'smuggling', 'no work of her own'] },
    { id: 'married', when: 2, ask: 'Did she marry?', a: ['never married', 'married'] },
    { id: 'child', when: 2, ask: 'Did she have a child?', a: ['no child', 'a child'] },
    { id: 'wreck', when: 2, ask: 'Was she on the ship that was wrecked?', a: ['not on the wreck', 'survived the wreck'] },
    { id: 'prison', when: 2, ask: 'Was she ever in prison?', a: ['never in prison', 'was in prison'] },
    { id: 'betrayal', when: 2, ask: 'Did she inform on her brother?', a: ['informed on nobody', 'informed on her brother'] },
    { id: 'returned', when: 3, ask: 'Did she come back?', a: ['had nothing to come back from', 'never came back', 'came back'] },
    { id: 'widowed', when: 3, ask: 'Was she widowed?', a: ['not widowed', 'was widowed'] },
    { id: 'reconciled', when: 3, ask: 'Did her brother forgive her?', a: ['was forgiven nothing', 'was forgiven by her brother'] },
    { id: 'age', when: 4, ask: 'How old was she when she died?', a: ['died young', 'died in middle age', 'died old'] },
    { id: 'death', when: 4, ask: 'How did she die?', a: ['at sea', 'of fever', 'in childbirth', 'in a cell', 'in her sleep'] },
    { id: 'beside', when: 4, ask: 'Who was with her at the end?', a: ['nobody', 'her husband', 'her child', 'her brother'] },
  ];
  const F = Object.fromEntries(FACTS.map((f, i) => [f.id, i]));
  // Necessity: what cannot be, whatever anyone says. Each rule is checked once all its facts are set.
  const RULES = [
    [['school', 'work'], v => !(v.work === 2 && !v.school)],                       // teaching needs schooling
    [['left', 'work', 'wreck'], v => !(v.wreck && !v.left && v.work !== 0 && v.work !== 3)], // to be wrecked, be at sea
    [['work', 'prison', 'left'], v => !(v.prison && v.work !== 3 && v.left !== 1)],  // prison: smugglers and runaways only
    [['brother', 'betrayal'], v => !(v.betrayal && !v.brother)],
    [['work', 'betrayal'], v => !(v.betrayal && v.work !== 3)],                    // only a smuggler has something to tell
    [['left', 'returned'], v => (v.left === 0) === (v.returned === 0)],
    [['married', 'widowed'], v => !(v.widowed && !v.married)],
    [['betrayal', 'reconciled'], v => !(v.reconciled && !v.betrayal)],
    [['returned', 'reconciled'], v => !(v.reconciled && v.returned === 1)],        // forgiveness was given in person
    [['age', 'widowed'], v => !(v.age === 0 && v.widowed)],
    [['age', 'reconciled'], v => !(v.age === 0 && v.reconciled)],
    [['age', 'death'], v => !(v.death === 4 && v.age !== 2)],                       // only the old die in their sleep
    [['age', 'death', 'child'], v => !(v.death === 2 && (v.age === 2 || !v.child))],
    [['prison', 'death'], v => !(v.death === 3 && !v.prison)],
    [['left', 'work', 'death'], v => !(v.death === 0 && !v.left && v.work !== 0 && v.work !== 3)],
    [['married', 'widowed', 'beside'], v => !(v.beside === 1 && (!v.married || v.widowed))],
    [['child', 'beside'], v => !(v.beside === 2 && !v.child)],
    [['brother', 'betrayal', 'reconciled', 'beside'], v => !(v.beside === 3 && (!v.brother || (v.betrayal && !v.reconciled)))],
    [['returned', 'beside'], v => !(v.beside === 3 && v.returned === 1)],
    [['death', 'beside'], v => !((v.death === 0 || v.death === 3) && v.beside !== 0)], // at sea, in a cell: alone
  ].map(([ids, ok]) => ({ last: Math.max(...ids.map(i => F[i])), ok }));
  // Tendency: how common each thing is among women of this invented island. Weights multiply; nothing here is ever impossible.
  const pick = (t, i) => t[i];
  const weight = v => pick([.62, .2, .18], v.origin) * pick([.4, .6], v.brother) * (v.origin === 1 ? pick([.15, .85], v.school) : pick([.7, .3], v.school))
    * pick(v.origin === 2 ? [.45, .4, .15] : v.origin === 1 ? [.55, .1, .35] : [.72, .18, .1], v.left)
    * pick(v.origin === 1 ? [.05, .1, .3, .03, .52] : v.school ? [.3, .25, .35, .06, .04] : [.55, .33, 1, .09, .03], v.work)
    * pick(v.work === 2 ? [.6, .4] : [.25, .75], v.married) * pick(v.married ? [.2, .8] : [.88, .12], v.child)
    * pick([.95, .05], v.wreck) * pick(v.work === 3 ? [.6, .4] : [.94, .06], v.prison) * pick([.8, .2], v.betrayal) * pick([1, .7, .3], v.returned)
    * pick([.6, .4], v.widowed) * pick([.7, .3], v.reconciled) * pick([.2, .35, .45], v.age)
    * pick(v.work === 0 || v.work === 3 ? [.22, .4, .12, .08, .5] : [.06, .5, .12, .08, .6], v.death) * pick([.25, .3, .35, .1], v.beside);

  function build() {
    const K = FACTS.length, by = FACTS.map((_, i) => RULES.filter(r => r.last === i)), col = FACTS.map(() => []), w = [], v = {};
    (function rec(i) { if (i === K) { FACTS.forEach((f, j) => col[j].push(v[f.id])); w.push(weight(v)); return; }
      for (let a = 0; a < FACTS[i].a.length; a++) { v[FACTS[i].id] = a; if (by[i].every(r => r.ok(v))) rec(i + 1); } })(0);
    const n = w.length, W = Float64Array.from(w); let s = 0; for (const x of W) s += x; for (let i = 0; i < n; i++) W[i] /= s;
    return { n, K, facts: FACTS, col: col.map(c => Uint8Array.from(c)), mu: W };
  }
  /* Interpretation: a reader's rule for turning facts into a character. The world contains no such thing. */
  const READINGS = {
    runaway: { name: 'the one who got away', score: v => 2 * (v('left') === 1) + (v('returned') === 1) + (v('married') === 0) + (v('beside') === 0) + (v('work') === 3) },
    faithful: { name: 'the faithful one', score: v => 2 * (v('beside') === 1) + (v('married') === 1) + (v('left') === 0) + (v('returned') === 2) + (v('child') === 1) },
    penitent: { name: 'the penitent', score: v => 2 * v('betrayal') + 2 * v('reconciled') + v('prison') + (v('returned') === 2) },
    unlucky: { name: 'the unlucky one', score: v => v('wreck') * 2 + v('prison') + v('widowed') + (v('age') === 0) + (v('origin') === 2) + (v('beside') === 0) },
  };
  const reading = (W, id) => { const s = READINGS[id].score, out = new Uint8Array(W.n); for (let i = 0; i < W.n; i++) out[i] = s(f => W.col[F[f]][i]); return out; };

  /* ---- Respondents: rules for choosing among groups ----
     g: array of {n: lives in the group, m: their weight}. Returns probabilities. */
  const tie = (g, best) => { const k = g.reduce((a, x) => a + (x.n === best), 0); return g.map(x => x.n === best ? 1 / k : 0); };
  const RESP = {
    exact: g => { let s = 0; for (const x of g) s += x.m; return g.map(x => x.m / s); },
    toss: g => g.map(() => 1 / g.length),
    miser: g => tie(g, Math.max(...g.map(x => x.n))),
    dramatist: g => tie(g, Math.min(...g.map(x => x.n))),
    count: g => { let s = 0; for (const x of g) s += x.n; return g.map(x => x.n / s); }, // exact, for a population where all lives are equally common
  };
  const heed = a => g => { let s = 0; const p = g.map(x => Math.pow(x.m, a)); for (const x of p) s += x; return p.map(x => x / s); }; // a=1 exact, a=0 coin-tosser
  function cut(W, S, col, test) { // test undefined: one group per answer; else yes/no by lookup table
    const g = new Map(); for (let j = 0; j < S.length; j++) { const i = S[j], k = test ? test[col[i]] : col[i]; let q = g.get(k); if (!q) g.set(k, q = { k, n: 0, m: 0 }); q.n++; q.m += W.mu[i]; } return [...g.values()].sort((a, b) => a.k - b.k); }
  const keep = (S, col, k, test) => S.filter(i => (test ? test[col[i]] : col[i]) === k);
  root.Lives = { rng, FACTS, F, RULES, READINGS, RESP, heed, build, reading, cut, keep };
})(typeof module !== 'undefined' ? module.exports : window);
