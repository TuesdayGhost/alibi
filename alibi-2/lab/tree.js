// Exact distribution over whole lives produced by an interviewer (choose) and a respondent (resp). No sampling.
const { Lives: L } = require('../life.js');
const W = L.build(), N = W.n, K = W.K, card = W.facts.map(f => f.a.length);
const all = () => Int32Array.from({ length: N }, (_, i) => i);
const lg = Math.log2;
// yes/no questions available: "is fact f one of these values?" (every split of a fact's values, up to swapping yes and no)
const SPLITS = card.map(c => { const o = []; for (let m = 1; m < (1 << c) - 1; m++) if (!(m & 1)) o.push(Uint8Array.from({ length: c }, (_, v) => m >> v & 1)); return o; });
function run(choose, resp, onq) { // returns P(life), number of real questions asked per life
  const P = new Float64Array(N), Q = new Uint8Array(N);
  (function rec(S, p, q, st) {
    if (S.length === 1) { P[S[0]] = p; Q[S[0]] = q; return; }
    const c = choose(S, st), g = L.cut(W, S, W.col[c.f], c.test), next = c.next === undefined ? st : c.next;
    if (g.length === 1) return rec(S, p, q, next);
    const pr = resp(g, c, S); if (onq) onq(S, c, g, p);
    g.forEach((x, j) => { if (pr[j] > 0) rec(L.keep(S, W.col[c.f], x.k, c.test), p * pr[j], q + 1, next); });
  })(all(), 1, 0, 0);
  return { P, Q };
}
const list = order => (S, st) => ({ f: order[st], next: st + 1 });                       // open questions in a fixed order
const listYN = order => { const seq = []; for (const f of order) for (let v = card[f] - 1; v > 0; v--) seq.push({ f, test: Uint8Array.from({ length: card[f] }, (_, x) => +(x === v)) }); return (S, st) => ({ ...seq[st], next: st + 1 }); };
const hist = (S, w) => { const h = card.map(c => new Float64Array(c)); let t = 0; for (let j = 0; j < S.length; j++) { const i = S[j], m = w[i]; t += m; for (let k = 0; k < K; k++) h[k][W.col[k][i]] += m; } return [h, t]; };
const one = new Float64Array(N).fill(1);
// Efficient interviewer: with belief q, always ask the available yes/no question nearest to fifty-fifty.
const efficient = q => S => { const [h, t] = hist(S, q), [n] = hist(S, one); let b = null, bd = 9; for (let k = 0; k < K; k++) for (const T of SPLITS[k]) { let m = 0, c = 0; for (let v = 0; v < T.length; v++) if (T[v]) { m += h[k][v]; c += n[k][v]; } if (!c || c === S.length) continue; const d = Math.abs(m / t - .5); if (d < bd) { bd = d; b = { f: k, test: T }; } } return b; };
const norm = a => { let s = 0; for (const x of a) s += x; return Float64Array.from(a, x => x / s); };
const KL = (p, q) => { let s = 0; for (let i = 0; i < p.length; i++) if (p[i] > 0) s += q[i] > 0 ? p[i] * lg(p[i] / q[i]) : Infinity; return s; };
const TV = (p, q) => { let s = 0; for (let i = 0; i < p.length; i++) s += Math.abs(p[i] - q[i]); return s / 2; };
const mean = (P, f) => { let s = 0; for (let i = 0; i < N; i++) if (P[i]) s += P[i] * f(i); return s; };
const tilt = (id, b) => { const s = L.reading(W, id); return norm(W.mu.map((m, i) => m * Math.exp(b * s[i]))); };
const shuffle = (a, r) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
module.exports = { L, W, N, K, card, F: L.F, all, lg, SPLITS, run, list, listYN, efficient, hist, one, norm, KL, TV, mean, tilt, shuffle, RESP: L.RESP };
