const L=require('../life.js').Lives;const W=L.build(),n=W.n,K=W.K;console.log('n',n,'min mu',W.mu.reduce((a,b)=>Math.min(a,b)),'collision',W.mu.reduce((a,b)=>a+b*b,0));
function law(order,h){const P=new Float64Array(n).fill(1);let gs=[Uint32Array.from({length:n},(_,i)=>i)];
 for(const f of order){const c=W.col[f],nx=[];for(const S of gs){const b=[[],[],[],[],[]],m=[0,0,0,0,0];for(const i of S){b[c[i]].push(i);m[c[i]]+=W.mu[i]}
  const ks=[0,1,2,3,4].filter(k=>b[k].length);const p=h(ks.map(k=>({n:b[k].length,m:m[k]})));ks.forEach((k,j)=>{for(const i of b[k])P[i]*=p[j];nx.push(b[k])})}gs=nx}return [P,gs.length]}
const fw=[...Array(K).keys()],bw=[...fw].reverse();
const marg=(P,f,a)=>{let s=0;for(let i=0;i<n;i++)if(W.col[L.F[f]][i]===a)s+=P[i];return s};
const ov=(P,Q)=>{let s=0;for(let i=0;i<n;i++)s+=Math.min(P[i],Q[i]);return s};
const [A,na]=law(fw,L.RESP.toss),[B]=law(bw,L.RESP.toss);
console.log('leaves',na,'betray fw,bw,mu',marg(A,'betrayal',1),marg(B,'betrayal',1),marg(W.mu,'betrayal',1),'recon',marg(A,'reconciled',1),marg(B,'reconciled',1),'overlap',ov(A,B),'withmu',ov(A,W.mu),ov(B,W.mu));
for(const o of[fw,bw]){const[E]=law(o,L.RESP.exact);let d=0;for(let i=0;i<n;i++)d=Math.max(d,Math.abs(E[i]/W.mu[i]-1));console.log('exact max rel err',d)}
// 7
function run(beta,readid,depth,eps,rnd){const R=L.reading(W,readid),q=new Float64Array(n);let Z=0;for(let i=0;i<n;i++)Z+=q[i]=W.mu[i]*Math.exp(beta*R[i]);for(let i=0;i<n;i++)q[i]/=Z;
 let mu=0,to=0,Es=0,gap=[],tieN=0;
 (function rec(S,d,score,pt,qs){let ms=0;for(const i of S)ms+=W.mu[i];const fin=()=>{const c=score>1e-12?1:score<-1e-12?0:.5;mu+=c*ms;to+=c*pt;Es+=ms*score};
  if(d===0||S.length===1){fin();return}
  const c=[];for(let f=0;f<K;f++){const g=[0,0,0,0,0],N=[0,0,0,0,0],cc=W.col[f];for(const i of S){g[cc[i]]+=q[i];N[cc[i]]++}const ks=[0,1,2,3,4].filter(k=>N[k]);for(let m=1;m<(1<<(ks.length-1));m++){let a=0,mask=0;ks.forEach((k,j)=>{if(m>>j&1){a+=g[k];mask|=1<<k}});c.push([Math.abs(a/qs-.5),f,mask,a])}}
  c.sort((x,y)=>x[0]-y[0]);gap.push(c.length>1?c[1][0]-c[0][0]:1);if(c.length>1&&c[1][0]-c[0][0]<1e-9)tieN++;
  let cand=c.filter(x=>x[0]<=c[0][0]+eps);const x=rnd?cand[Math.floor(rnd()*cand.length)]:cand[0];
  const Y=[],N=[];for(const i of S)((x[2]>>W.col[x[1]][i])&1?Y:N).push(i);
  rec(Y,d-1,score+Math.log2(2*x[3]/qs),pt/2,x[3]);rec(N,d-1,score+Math.log2(2*(1-x[3]/qs)),pt/2,qs-x[3]);
 })([...Array(n).keys()],depth,0,1,1);return{mu,to,Es,tieN,nodes:gap.length}}
for(const d of [1,2,3,5,11,14,16]){const z=run(1.5,'penitent',d,0,null);console.log('depth',d,z.mu.toFixed(3),z.to.toFixed(3))}
const rr=L.rng(9);for(const d of [4,8,9,10,12]){const x=[];for(let t=0;t<10;t++)x.push(run(1.5,'penitent',d,.01,rr));console.log('eps.01 depth',d,'real',Math.min(...x.map(z=>z.mu)).toFixed(3),Math.max(...x.map(z=>z.mu)).toFixed(3),'toss',Math.min(...x.map(z=>z.to)).toFixed(3),Math.max(...x.map(z=>z.to)).toFixed(3),'real<toss',x.filter(z=>z.mu<z.to).length)}
for(const id of ['runaway','faithful','unlucky']){const z=run(1.5,id,8,0,null);console.log(id,z.mu.toFixed(3),z.to.toFixed(3))}
