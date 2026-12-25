// Failed prediction: "an even cut erases every temperament". Even BY HOW MUCH? A maximiser reacts to a difference of one life.
const T = require('./tree.js'); const { W, N, L } = T;
function law(ids, resp) { const P = new Float64Array(N); (function rec(S, p) { if (S.length === 1) { P[S[0]] = p; return; } const h = S.length >> 1, A = S.slice(0, h), B = S.slice(h), pr = resp([A, B].map(X => ({ n: X.length, m: X.reduce((s, i) => s + W.mu[i], 0) }))); if (pr[0]) rec(A, p * pr[0]); if (pr[1]) rec(B, p * pr[1]); })(ids, 1); return P; }
const ids = [...Array(N).keys()];
for (const [nm, S] of [['65,536 lives: every cut exactly even', ids.slice(0, 65536)], ['80,193 lives: some cuts uneven by one life', ids]]) { const P = ['toss', 'miser', 'dramatist'].map(r => law(S, L.RESP[r])); console.log(nm.padEnd(46), 'toss-miser', T.TV(P[0], P[1]).toFixed(3), ' toss-dramatist', T.TV(P[0], P[2]).toFixed(3), ' miser-dramatist', T.TV(P[1], P[2]).toFixed(3)); }
