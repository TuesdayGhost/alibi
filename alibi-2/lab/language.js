// Is the mirror limited by language? The interviewer may use any yes/no function of 1, 2 or 3 facts, or any grouping at all.
const T = require('./tree.js'); const { W, N, K, L, card } = T;
const rd = Object.fromEntries(Object.keys(L.READINGS).map(k => [k, L.reading(W, k)])), hi = { runaway: 4, faithful: 5, penitent: 3, unlucky: 3 };
function halve(w) { // split cells into two groups with nearly equal weight: largest first into the lighter side
  const ix = [...w.keys()].filter(i => w[i] > 0).sort((a, b) => w[b] - w[a]); let a = 0, b = 0; const side = new Uint8Array(w.length); for (const i of ix) if (a <= b) a += w[i]; else { b += w[i]; side[i] = 1; } return [side, Math.abs(a - b) / (a + b), ix.length]; }
const sets = k => { const o = []; const rec = (s, a) => { if (a.length === k) { o.push(a); return; } for (let i = s; i < K; i++) rec(i + 1, [...a, i]); }; rec(0, []); return o; };
function runLang(q, size, resp = 'toss') { const P = new Float64Array(N), Q = new Uint8Array(N), C = sets(size), code = new Uint16Array(N);
  (function rec(S, p, d) { if (S.length === 1) { P[S[0]] = p; Q[S[0]] = d; return; }
    let side, cells = null;
    if (size === 99) { const [s] = halve(Float64Array.from(S, i => q[i])); side = s; }
    else { let bd = 9, best = null; const cand = S.length > 4000 ? C : C; for (const c of cand) { let m = 1; for (const f of c) m *= card[f]; const w = new Float64Array(m); for (let j = 0; j < S.length; j++) { let x = 0; const i = S[j]; for (const f of c) x = x * card[f] + W.col[f][i]; w[x] += q[i]; } const [s, u, cnt] = halve(w); if (cnt > 1 && u < bd) { bd = u; best = [c, s]; if (u < 1e-3) break; } }
      if (!best) best = [null]; const [c, s] = best; side = new Uint8Array(S.length); if (c) for (let j = 0; j < S.length; j++) { let x = 0; for (const f of c) x = x * card[f] + W.col[f][S[j]]; side[j] = s[x]; } }
    const A = [], B = []; let ma = 0, mb = 0; S.forEach((i, j) => { if (side[j]) { B.push(i); mb += W.mu[i]; } else { A.push(i); ma += W.mu[i]; } }); if (!A.length || !B.length) throw Error('stuck'); const pa = resp === 'toss' ? .5 : ma / (ma + mb);
    rec(Int32Array.from(A), p * pa, d + 1); rec(Int32Array.from(B), p * (1 - pa), d + 1); })(T.all(), 1, 0); return { P, Q }; }
const b = process.argv[2], q = b === 'truth' ? W.mu : T.tilt(b, b === 'penitent' ? 1.5 : 1.2);
const rate = P => b === 'truth' ? '' : (100 * T.mean(P, i => rd[b][i] >= hi[b])).toFixed(1) + '%';
for (const [nm, s] of [['one fact at a time', 1], ['any function of two facts', 2], ['any function of three facts', 3], ['any grouping of lives', 99]]) { const { P, Q } = runLang(q, s); console.log(`${b.padEnd(9)} ${nm.padEnd(28)} KL(belief|found) ${T.KL(q, P).toFixed(3)} bits   believed ${rate(q)} found ${rate(P)} true ${rate(W.mu)}   questions ${T.mean(P, i => Q[i]).toFixed(2)}`); }
if (b === 'penitent') { const { P } = runLang(q, 99, 'exact'); console.log('a real person, any grouping: KL(truth|found)', T.KL(W.mu, P).toFixed(9), 'found', rate(P)); }
