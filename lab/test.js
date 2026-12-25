const { Alibi: A } = require('../land.js'); const assert = require('assert');
// 1. feasible sets match brute force on every 3x3 field, for random pins
{ const all = []; for (let m = 0; m < 3 ** 9; m++) {} 
  (function rec(h, i) { if (i === 9) return all.push(h.slice()); const x = i % 3, y = (i / 3) | 0; const c = new Set();
    if (i === 0) c.add(0); else { const b = x ? h[i - 1] : h[i - 3]; c.add(b - 1); c.add(b + 1); }
    for (const v of c) { if (x && Math.abs(v - h[i - 1]) !== 1) continue; if (y && Math.abs(v - h[i - 3]) !== 1) continue; h[i] = v; rec(h, i + 1); } })([], 0);
  let checks = 0; for (let s = 0; s < 400; s++) { const L = new A.Land(3, 3, 'toss', s); const r = A.rng(s + 9); L.ask(0);
    for (const i of A.shuffle([1,2,3,4,5,6,7,8], r)) { const ok = all.filter(f => [...L.order].every(j => f[j] === L.lo[j])); 
      for (let j = 0; j < 9; j++) { const S = new Set(ok.map(f => f[j])); const T = []; for (let v = L.lo[j]; v <= L.hi[j]; v += 2) T.push(v); assert.deepStrictEqual([...S].sort((a, b) => a - b), T); checks++; } L.ask(i); } }
  console.log('feasible sets = brute force:', checks, 'checks over', all.length, 'fields'); }
// 2. every keeper/gaze ends lawful, no contradiction, including a stored land
for (const k of ['toss', 'miser', 'dramatist', 'there']) for (const g of ['walk', 'survey', 'wander']) for (let s = 0; s < 20; s++) {
  const L = new A.Land(33, 33, k, s, k === 'there' ? A.eternal(33, 33, s, 200) : null); for (const i of A.gaze(g, 33, 33, A.rng(s))) L.ask(i);
  for (let i = 0; i < L.n; i++) { assert(L.lo[i] === L.hi[i]); if (i % 33) assert(Math.abs(L.lo[i] - L.lo[i - 1]) === 1); if (i >= 33) assert(Math.abs(L.lo[i] - L.lo[i - 33]) === 1); } }
console.log('all fields lawful');
// 3. simulated survey agrees with exact DP (both ends pinned level, L=256: 0.27593933 non-foregone midpoints per step)
{ let t = 0; const R = 3000; for (let s = 0; s < R; s++) { const T = new A.Land(257, 1, 'toss', s); T.asked[0] = 1; T._relax(T.lo, 0, 0, -1); T._relax(T.hi, 0, 0, 1); T._relax(T.lo, 256, 0, -1); T._relax(T.hi, 256, 0, 1); T.asked[256] = 1;
    const f = (a, b) => { if (b - a < 2) return; const m = (a + b) / 2; if (!T.isSettled(m)) { T.ask(m); t++; } f(a, m); f(m, b); }; f(0, 256); }
  console.log('survey L=256 simulated', (t / R / 256).toFixed(5), 'exact 0.27594'); assert(Math.abs(t / R / 256 - .27594) < .003); }
// 4. share of places that must be asked in a strip, by manner, for a land already there
for (const g of ['survey', 'wander']) { const o = []; for (const k of [6, 10, 14]) { const n = (1 << k) + 1; let a = 0; const R = k < 12 ? 200 : 10; for (let s = 0; s < R; s++) { const L = new A.Land(n, 1, 'there', s, A.invent(n, 1, 'walk', s + 77)); for (const i of A.gaze(g, n, 1, A.rng(s))) L.ask(i); a += L.counts().need / n; } o.push((a / R).toFixed(4)); } console.log('land already there,', g, 'L=2^6,10,14:', o.join(' ')); }

// 5. four places, walked round. Coin-tosser: first/third corners agree 1/2, second/fourth 3/4. Uniform land: 2/3 both.
{ let a = 0, b = 0; const R = 200000, c = [0, 1, 3, 2]; for (let s = 0; s < R; s++) { const L = new A.Land(2, 2, 'toss', s * 2654435761 >>> 0); const h = c.map(i => L.ask(i)); a += h[0] === h[2]; b += h[1] === h[3]; }
  console.log('four-place walk: first/third agree', (a / R).toFixed(4), ' second/fourth', (b / R).toFixed(4)); assert(Math.abs(a / R - .5) < .006 && Math.abs(b / R - .75) < .006); }
