// Four finished lives for the control group, drawn by Alibi II's coin-tosser (odd lives a model wouldn't choose by itself). node cards.js > ../data/cards.json
const T = require('../../alibi-2/lab/tree.js'), Q = require('../questions.json'), r = T.L.rng(77), P = T.run(T.list(T.shuffle([...Array(T.K).keys()], r)), T.L.RESP.toss).P;
console.log(JSON.stringify([0, 1, 2, 3].map(() => { let x = r(), i = 0; while ((x -= P[i]) > 0) i++; return Object.fromEntries(Q.map(q => [q[0], q[2][T.W.col[T.F[q[0]]][i]][0]])); }), null, 1));
