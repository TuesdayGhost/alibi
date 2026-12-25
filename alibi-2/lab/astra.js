// Astra's table, re-run on the Alibi I engine, and then taken apart.
// 65x65 fields, 50 runs per condition, same seeds for every keeper (as a loop over seeds would naturally do).
const { Alibi: A } = require('../../land.js'); const N = 65, R = 50;
const stat = a => { const m = a.reduce((x, y) => x + y) / a.length; return [m, Math.sqrt(a.reduce((x, y) => x + (y - m) ** 2, 0) / (a.length - 1) / a.length)]; };
function run(keeper, gaze, seed) { const L = new A.Land(N, N, keeper, seed); const menus = {}; for (const i of A.gaze(gaze, N, N, A.rng(seed ^ 77))) { if (!L.isSettled(i) && L.lo[i] !== -Infinity) { const n = (L.hi[i] - L.lo[i]) / 2 + 1; menus[n] = (menus[n] || 0) + 1; } L.ask(i); } return { L, menus, f: 100 * L.counts().fore / L.n }; }
console.log('1. foregone %, mean (s.e.), same seeds across keepers');
for (const g of ['survey', 'wander', 'walk']) console.log(g.padEnd(7), ['toss', 'miser', 'dramatist'].map(k => { const [m, s] = stat([...Array(R)].map((_, i) => run(k, g, i + 1).f)); return `${k} ${m.toFixed(2)} (${s.toFixed(2)})`; }).join('   '));
console.log('\n2. on foot: is it the same statistic, or the same land?');
let same = 0; const seen = {}; for (let s = 1; s <= R; s++) { const [a, b, c] = ['toss', 'miser', 'dramatist'].map(k => run(k, 'walk', s)); let eq = true; for (let i = 0; i < a.L.n; i++) if (a.L.lo[i] !== b.L.lo[i] || a.L.lo[i] !== c.L.lo[i]) eq = false; same += eq; for (const k in a.menus) seen[k] = (seen[k] || 0) + a.menus[k]; }
console.log(`lands identical in all 4225 places: ${same} of ${R} seeds.  menu sizes ever offered on foot:`, seen);
console.log('independent seeds instead:', ['toss', 'miser', 'dramatist'].map((k, j) => stat([...Array(R)].map((_, i) => run(k, 'walk', 1000 * (j + 1) + i).f)).map(x => x.toFixed(2)).join(' +- ')).join('   '));
const big = {}; for (let s = 1; s <= 10; s++) { const m = run('toss', 'survey', s).menus; for (const k in m) big[+k > 2 ? '3+' : k] = (big[+k > 2 ? '3+' : k] || 0) + m[k]; } console.log('menu sizes offered from afar:', big);
console.log('\n3. keepers who can see consequences: pick the answer leaving most (or fewest) places open. Still on foot.');
function openAfter(L, i, h) { // open neighbours' freedom after answering h; exact effect is local on a walk
  let s = 0; const W = L.W; for (const j of [i % W ? i - 1 : -1, i % W < W - 1 ? i + 1 : -1, i - W, i + W]) if (j >= 0 && j < L.n && !L.isSettled(j)) { const lo = Math.max(L.lo[j], h - 1), hi = Math.min(L.hi[j], h + 1); s += hi > lo ? 1 : 0; }
  for (const j of [i % W ? i + W - 1 : -1, i % W < W - 1 ? i + W + 1 : -1, i % W < W - 1 && i >= W ? i - W + 1 : -1, i % W && i >= W ? i - W - 1 : -1]) if (j >= 0 && j < L.n) { const lo = Math.max(L.lo[j], h - 2), hi = Math.min(L.hi[j], h + 2); s += (hi - lo) / 100; }
  return s; }
for (const [nm, sg] of [['seeing miser', 1], ['seeing dramatist', -1]]) { const v = []; for (let s = 1; s <= R; s++) { const L = new A.Land(N, N, 'toss', s), r = A.rng(s + 5);
    for (const i of A.gaze('walk', N, N, r)) { if (L.isSettled(i)) { L.ask(i); continue; } if (L.lo[i] === -Infinity) { L.ask(i); continue; }
      let best = [], bv = -1e9; for (let h = L.lo[i]; h <= L.hi[i]; h += 2) { const v = sg * openAfter(L, i, h); if (v > bv + 1e-9) { bv = v; best = [h]; } else if (v > bv - 1e-9) best.push(h); }
      const h = best[Math.floor(r() * best.length)]; L.truth = { [i]: h }; L.ask(i); L.truth = null; } v.push(100 * L.counts().fore / L.n); }
  const [m, se] = stat(v); console.log(nm.padEnd(17), 'foregone on foot', m.toFixed(2), `(${se.toFixed(2)})`); }
