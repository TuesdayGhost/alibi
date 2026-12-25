// The mirror. An efficient interviewer with belief q questions a respondent who heeds reality to degree a (a=1 exact, a=0 coin-tosser).
const T = require('./tree.js'); const { W, N, L } = T;
const Ent = p => { let h = 0; for (const x of p) if (x) h -= x * T.lg(x); return h; };
const rd = Object.fromEntries(Object.keys(L.READINGS).map(k => [k, L.reading(W, k)])); const hi = { runaway: 4, faithful: 5, penitent: 3, unlucky: 3 };
const rate = (P, id) => 100 * T.mean(P, i => rd[id][i] >= hi[id]);
const noise = seed => { const r = L.rng(seed); return T.norm(W.mu.map(m => m * Math.exp(3 * (r() + r() + r() - 1.5)))); };
const beliefs = { 'the truth': W.mu, runaway: T.tilt('runaway', 1.2), faithful: T.tilt('faithful', 1.2), penitent: T.tilt('penitent', 1.5), unlucky: T.tilt('unlucky', 1.2), 'arbitrary': noise(5) };
console.log('KL in bits over the whole life. "found" = law of the life the interview produces.');
for (const [bn, q] of Object.entries(beliefs)) { const ch = T.efficient(q); console.log(`\nbelief: ${bn}.  entropy ${Ent(q).toFixed(2)} bits, distance from truth KL(q|mu) ${T.KL(q, W.mu).toFixed(2)}`);
  for (const a of [0, .25, .5, .75, 1]) { const { P, Q } = T.run(ch, L.heed(a)); const mix = T.norm(q.map((x, i) => Math.pow(x, 1 - a) * Math.pow(W.mu[i], a)));
    console.log(` heeds reality ${a.toFixed(2)}: KL(belief|found) ${T.KL(q, P).toFixed(3)}  KL(truth|found) ${T.KL(W.mu, P).toFixed(3)}  TV to belief ${T.TV(P, q).toFixed(3)}  TV to geometric mix ${T.TV(P, mix).toFixed(3)}  questions ${T.mean(P, i => Q[i]).toFixed(2)}` + (rd[bn] ? `   "${bn}": believed ${rate(q, bn).toFixed(1)}% found ${rate(P, bn).toFixed(1)}% true ${rate(W.mu, bn).toFixed(2)}%` : '')); } }
console.log('\nTwo biographers, one coin-tosser: overlap (1-TV) of the people they find, against overlap of what they believed');
const ks = ['runaway', 'faithful', 'penitent', 'unlucky'], PP = ks.map(k => T.run(T.efficient(beliefs[k]), T.RESP.toss).P);
for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) console.log(ks[i], '/', ks[j], ' found', (1 - T.TV(PP[i], PP[j])).toFixed(3), ' believed', (1 - T.TV(beliefs[ks[i]], beliefs[ks[j]])).toFixed(3));
