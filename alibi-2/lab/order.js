// 1. Does the order of questions shape the person?  2. How much of a life is foregone once you have asked about the end?
const T = require('./tree.js'); const { W, N, K, F, L, lg } = T;
const fwd = [...Array(K).keys()], back = [...fwd].reverse(), r = L.rng(3), rnd = [...Array(12)].map(() => T.shuffle([...fwd], r));
const c = id => W.col[F[id]];
const events = i => (c('left')[i] > 0) + c('married')[i] + c('child')[i] + c('wreck')[i] + c('prison')[i] + c('betrayal')[i] + (c('returned')[i] === 2) + c('widowed')[i] + c('reconciled')[i];
const show = (nm, { P, Q }) => console.log(nm.padEnd(34), 'events', T.mean(P, events).toFixed(2), ' died young', T.mean(P, i => c('age')[i] === 0).toFixed(3), ' prison', T.mean(P, i => c('prison')[i]).toFixed(3), ' informed', T.mean(P, i => c('betrayal')[i]).toFixed(3), ' alone at end', T.mean(P, i => c('beside')[i] === 0).toFixed(3), ' asked', T.mean(P, i => Q[i]).toFixed(2), 'of', K);
const keepP = {};
for (const rn of ['exact', 'toss', 'miser', 'dramatist']) { console.log('--', rn);
  for (const [o, ord] of [['birth to death', fwd], ['death to birth', back]]) { keepP[rn + o] = T.run(T.list(ord), T.RESP[rn]); show(o + ', open questions', keepP[rn + o]); }
  for (const [o, ord] of [['birth to death', fwd], ['death to birth', back]]) { keepP[rn + o + 'yn'] = T.run(T.listYN(ord), T.RESP[rn]); show(o + ', yes or no', keepP[rn + o + 'yn']); } }
console.log('\nResidue: share of a person that survives every order of asking = sum over lives of the smallest probability any order gives it');
for (const rn of ['exact', 'toss', 'miser', 'dramatist']) { const Ps = [fwd, back, ...rnd].map(o => T.run(T.list(o), T.RESP[rn]).P); const m = Float64Array.from(Ps[0]); const out = []; for (let k = 1; k < Ps.length; k++) { let s = 0; for (let i = 0; i < N; i++) { m[i] = Math.min(m[i], Ps[k][i]); s += m[i]; } if ([1, 2, 5, 13].includes(k)) out.push(`${k + 1} orders ${s.toFixed(4)}`); } console.log(rn.padEnd(10), out.join('   ')); }
console.log('\nWhat is settled about the other 13 facts after three questions');
const H = (P, cols) => { const m = new Map(); for (let i = 0; i < N; i++) if (P[i]) { let k = 0; for (const j of cols) k = k * 6 + W.col[j][i]; m.set(k, (m.get(k) || 0) + P[i]); } let h = 0; for (const p of m.values()) h -= p * lg(p); return h; };
const Hrest = (cols, rest) => H(W.mu, [...cols, ...rest]) - H(W.mu, cols);
for (const [nm, ids] of [['childhood (origin, brother, school)', ['origin', 'brother', 'school']], ['ending (age, death, beside)', ['age', 'death', 'beside']], ['middle (work, prison, betrayal)', ['work', 'prison', 'betrayal']], ['ending, latest first: beside, death, returned', ['beside', 'death', 'returned']]]) {
  const cols = ids.map(i => F[i]), rest = fwd.filter(k => !cols.includes(k)); const res = {};
  for (const rn of ['exact', 'toss']) { let forced = 0, left = 0; (function rec(S, p, d) { if (d === 3) { const g = rest.filter(k => { const v = W.col[k][S[0]]; return S.every(i => W.col[k][i] === v); }).length; forced += p * g; left += p * S.length / N; return; } const g = L.cut(W, S, W.col[cols[d]]); const pr = T.RESP[rn](g); g.forEach((x, j) => rec(L.keep(S, W.col[cols[d]], x.k), p * pr[j], d + 1)); })(T.all(), 1, 0); res[rn] = [forced, left]; }
  console.log(nm.padEnd(46), 'facts forced: real', res.exact[0].toFixed(2), ' tossed', res.toss[0].toFixed(2), '| lives left: real', (100 * res.exact[1]).toFixed(1) + '%', 'tossed', (100 * res.toss[1]).toFixed(1) + '%', '| bits told about the rest', (H(W.mu, rest) - Hrest(cols, rest)).toFixed(3)); }
const beg = ['origin', 'brother', 'school'].map(i => F[i]), end = ['age', 'death', 'beside'].map(i => F[i]);
console.log('ending tells beginning', (H(W.mu, beg) - Hrest(end, beg)).toFixed(4), 'bits; beginning tells ending', (H(W.mu, end) - Hrest(beg, end)).toFixed(4), 'bits');
