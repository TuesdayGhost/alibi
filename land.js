/* Alibi core. One law: neighbouring places differ in height by exactly one step.
   Works for a strip (H=1) or a field. A keeper decides how the land answers. No dependencies. */
(function (root) {
  function rng(seed) { // mulberry32
    let a = seed >>> 0;
    return () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  const KEEPERS = {
    // each receives the count n of possible answers (lowest..highest) and returns an index
    toss: (n, r) => Math.floor(r() * n),
    miser: (n, r) => (n & 1 ? (n >> 1) : (n >> 1) - (r() < .5 ? 1 : 0)),
    dramatist: (n, r) => (r() < .5 ? 0 : n - 1),
  };
  class Land {
    constructor(W, H, keeper, seed, truth) {
      Object.assign(this, { W, H, keeper, r: rng(seed), truth: truth || null });
      const n = this.n = W * H;
      this.lo = new Float64Array(n).fill(-Infinity); this.hi = new Float64Array(n).fill(Infinity);
      this.asked = new Uint8Array(n); this.order = []; this.q = new Int32Array(n + 1); this.settled = 0;
    }
    isSettled(i) { return this.lo[i] === this.hi[i]; }
    ask(i) {
      if (this.asked[i]) return this.lo[i];
      let h;
      if (this.isSettled(i)) h = this.lo[i];
      else if (this.truth) h = this.truth[i];
      else if (this.lo[i] === -Infinity) h = 0;
      else h = this.lo[i] + 2 * KEEPERS[this.keeper]((this.hi[i] - this.lo[i]) / 2 + 1, this.r);
      if (h < this.lo[i] || h > this.hi[i]) throw new Error('contradiction at ' + i);
      const was = this.isSettled(i);
      this.asked[i] = was ? 2 : 1; this.order.push(i); // 2 = asked, but the answer was already foregone
      if (!was) { this._relax(this.lo, i, h, -1); this._relax(this.hi, i, h, 1); }
      return h;
    }
    _relax(a, x, h, s) {
      const { W, H, q } = this, cap = this.n + 1; a[x] = h; let n = 0, m = 0; q[m++] = x;
      while (n !== m) {
        const c = q[n++]; if (n === cap) n = 0; const cx = c % W, cy = (c / W) | 0, v = a[c] + s;
        for (let k = 0; k < 4; k++) {
          const y = k === 0 ? (cx ? c - 1 : -1) : k === 1 ? (cx < W - 1 ? c + 1 : -1) : k === 2 ? (cy ? c - W : -1) : (cy < H - 1 ? c + W : -1);
          if (y >= 0 && (s > 0 ? a[y] > v : a[y] < v)) { a[y] = v; q[m++] = y; if (m === cap) m = 0; }
        }
      }
    }
    counts() { let need = 0, fore = 0, open = 0;
      for (let i = 0; i < this.n; i++) if (this.asked[i] === 1) need++; else if (this.isSettled(i)) fore++; else open++;
      return { need, fore, open }; }
  }
  function shuffle(a, r) { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
  // Three manners of looking.
  function gaze(kind, W, H, r) {
    const n = W * H;
    if (kind === 'walk') { const o = []; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) o.push(y * W + (y & 1 ? W - 1 - x : x)); return o; }
    if (kind === 'wander') return shuffle([...Array(n).keys()], r);
    const seen = new Uint8Array(n), o = []; let st = 1; while (st < Math.max(W, H) - 1) st *= 2;
    for (; st >= 1; st = st / 2) { const lv = [];
      for (let y = 0; y < H; y += st) for (let x = 0; x < W; x += st) { const i = y * W + x; if (!seen[i]) { seen[i] = 1; lv.push(i); } }
      if (st < 1.5) { for (let i = 0; i < n; i++) if (!seen[i]) { seen[i] = 1; lv.push(i); } }
      o.push(...shuffle(lv, r)); }
    return o;
  }
  function invent(W, H, kind, seed) { const L = new Land(W, H, 'toss', seed); for (const i of gaze(kind, W, H, rng(seed ^ 0x5bd1e995))) L.ask(i); return Float64Array.from(L.lo); }
  // A field with no history of looking: (near-)uniform among all lawful fields, by heat-bath flips.
  function eternal(W, H, seed, sweeps) {
    const r = rng(seed), h = new Float64Array(W * H); for (let i = 0; i < h.length; i++) h[i] = ((i % W) + ((i / W) | 0)) & 1;
    for (let t = 0; t < sweeps * W * H; t++) { const i = Math.floor(r() * h.length), x = i % W, y = (i / W) | 0;
      let v = null, ok = true; for (const j of [x ? i - 1 : -1, x < W - 1 ? i + 1 : -1, y ? i - W : -1, y < H - 1 ? i + W : -1]) if (j >= 0) { if (v === null) v = h[j]; else if (v !== h[j]) { ok = false; break; } }
      if (ok) h[i] = v + (r() < .5 ? 1 : -1); }
    return h;
  }
  root.Alibi = { rng, Land, gaze, invent, eternal, shuffle, KEEPERS };
})(typeof module !== 'undefined' ? module.exports : window);
