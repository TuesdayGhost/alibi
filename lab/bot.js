// Is the accusation game fair? Bots with a budget B on a strip of 241 places.
const { Alibi: A } = require('../land.js'); const N = 241;
function deal(s) { const r = A.rng(s * 7 + 3); const there = r() < .5; const v = r() < .5 ? 'walk' : (r() < .5 ? 'survey' : 'wander');
  return { there, v, L: new A.Land(N, 1, 'toss', s, there ? A.invent(N, 1, v, s + 5555) : null) }; }
function twoWays(L, B) { // walk a stretch, then look far apart; ask whether texture up close predicts drop far off
  const w = B >> 1, st = 20; let t = 0; for (let i = 0; i <= w; i++) L.ask(st + i);
  for (let i = 1; i < w; i++) if (L.lo[st + i + 1] - L.lo[st + i] !== L.lo[st + i] - L.lo[st + i - 1]) t++;
  const rho = (t + .5) / w; const pts = [240, 120, 180, 150, 210, 135, 165, 195, 225].slice(0, B - w);
  for (const p of pts) L.ask(p); const s = pts.slice().sort((a, b) => a - b); let z = 0, n = 0;
  for (let i = 1; i < s.length; i++) { const d = s[i] - s[i - 1], dh = L.lo[s[i]] - L.lo[s[i - 1]]; const V = Math.min(d * d, d * (1 - rho) / rho); z += dh * dh / V; n++; }
  return !(z / n > 2.2); }
const far = (L, B) => { const p = [0, 240, 120, 60, 180]; p.forEach(i => L.ask(i)); let m = 0; for (let i = 60; i <= 240; i += 60) m += Math.abs(L.lo[i] - L.lo[i - 60]) / 240; return m < .22; };
const near = (L, B) => { let t = 0; for (let i = 0; i <= B; i++) L.ask(100 + i); for (let i = 1; i < B; i++) if (L.lo[101 + i] - L.lo[100 + i] !== L.lo[100 + i] - L.lo[99 + i]) t++; return t / B < .3; };
const R = 4000; for (const [nm, f] of [['only walks', near], ['only looks from afar', far], ['both ways', twoWays]]) for (const B of [24, 40, 60]) {
  const c = {}; let ok = 0; for (let s = 0; s < R; s++) { const d = deal(s), g = f(d.L, B) === d.there; ok += g; const k = d.there ? 'there:' + d.v : 'invented'; (c[k] ||= [0, 0])[0] += g; c[k][1]++; }
  console.log(nm.padEnd(22), 'budget', B, 'right', (100 * ok / R).toFixed(1) + '%', Object.entries(c).map(([k, [a, b]]) => k + ' ' + (100 * a / b).toFixed(0) + '%').join('  ')); }
