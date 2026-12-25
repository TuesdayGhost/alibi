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
// within-period shuffles
const r=L.rng(5);const sh=()=>{const k=fw.map(i=>[L.FACTS[i].when+r()*.99,i]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);return k};
const v=[[],[],[]];for(let t=0;t<30;t++){const X=law(sh(),L.RESP.toss)[0],Y=law(sh().reverse(),L.RESP.toss)[0];v[0].push(marg(X,'betrayal',1));v[1].push(marg(Y,'betrayal',1));v[2].push(ov(X,Y))}
v.forEach((x,j)=>console.log(['fw','bw','ov'][j],'range within-period shuffles',Math.min(...x),x.reduce((a,b)=>a+b)/x.length,Math.max(...x)));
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
console.log('c7 exact',run(1.5,'penitent',8,0,null));
for(const e of[1e-9,.002,.01,.03]){const rs=[];for(let t=0;t<(e<1e-6?12:25);t++)rs.push(run(1.5,'penitent',8,e,r));const s=k=>{const x=rs.map(z=>z[k]);return[Math.min(...x),x.reduce((a,b)=>a+b)/x.length,Math.max(...x)].map(z=>z.toFixed(3)).join(' ')};console.log('eps',e,'real',s('mu'),'toss',s('to'),'frac real<toss',rs.filter(z=>z.mu<z.to).length/rs.length)}
for(const d of[4,6,7,9,10,12])console.log('depth',d,run(1.5,'penitent',d,0,null));
for(const b of[0,.5,1,2])console.log('beta',b,run(b,'penitent',8,0,null));
// 4 huffman on mu
{const heap=[];const idx=[...W.mu].map((m,i)=>[m,i]).sort((a,b)=>a[0]-b[0]);const N=2*n-1,w=new Float64Array(N),par=new Int32Array(N);idx.forEach((x,j)=>w[j]=x[0]);let a=0,b=n;for(let k=n;k<N;k++){let s=0;for(let t=0;t<2;t++){const j=(b>=k||(a<n&&w[a]<=w[b]))?a++:b++;s+=w[j];par[j]=k}w[k]=s}const dep=new Int32Array(N);for(let k=N-2;k>=0;k--)dep[k]=dep[par[k]]+1;let kl=0,rk=0,tv=0,ks=0;for(let j=0;j<n;j++){const p=2**-dep[j];ks+=p;kl+=w[j]*Math.log2(w[j]/p);rk+=p*Math.log2(p/w[j]);tv+=Math.abs(p-w[j])/2}console.log('huffman mu KL',kl,'reverse',rk,'TV',tv,'kraft',ks)}
