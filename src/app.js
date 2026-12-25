const {Land,gaze,invent,eternal,rng}=Alibi, $=s=>document.querySelector(s), still=matchMedia('(prefers-reduced-motion: reduce)').matches;
const css=n=>getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const C={ink:css('--ink'),mist:'246,246,251',land:css('--land'),line:css('--land-line'),mark:css('--mark'),sky:css('--sky')};
function fit(cv){const d=Math.min(devicePixelRatio||1,2),b=cv.getBoundingClientRect(),w=Math.round(b.width*d),h=Math.round(b.height*d);
  if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;}const g=cv.getContext('2d');g.setTransform(d,0,0,d,0,0);g.clearRect(0,0,b.width,b.height);return[g,b.width,b.height];}
const num=n=>n.toLocaleString('en-US'), seed=()=>(Math.random()*2**31)|0;

/* ---------- title: letters come into resolution as they are looked at ---------- */
$('#title').innerHTML=[...'Alibi'].map(c=>`<span aria-hidden="true" data-r="0">${c}</span>`).join('');
const letters=[...document.querySelectorAll('#title span')];
const sharpen=e=>{if(e.dataset.r<3)e.dataset.r=+e.dataset.r+1;};
letters.forEach(e=>e.addEventListener('pointerenter',()=>sharpen(e)));

/* ---------- the field ---------- */
const N=65; let F,shown,cur=N*32+32,running=null,hover=-1,zoom=2.4,mid=0,dirty=true;
const WHO={toss:'The coin-tosser chooses fairly among all the heights its earlier answers still allow.',
 miser:'The miser commits to as little as it can: always the middle of what is still possible.',
 dramatist:'The dramatist always gives the most extreme height it can get away with.',
 there:'This land was fixed before you arrived, drawn at random from all lawful lands. It only reads you its heights.'};
function newField(s){stop();const k=$('input[name=k]:checked').value;const sd=s??seed();
  F=new Land(N,N,k,sd,k==='there'?eternal(N,N,sd,900):null);
  shown={lo:new Float64Array(N*N).fill(-90),hi:new Float64Array(N*N).fill(90)};zoom=2.4;mid=0;$('#who').textContent=WHO[k];$('#where').textContent='Click the map to look somewhere.';read();}
function look(i){const was=F.isSettled(i);const h=F.ask(i);dirty=true;return[h,was];}
function read(){const c=F.counts(),n=F.n;const el=$('#reads');
  if(!c.need)el.innerHTML='Nothing has been asked. Every lawful height is still possible everywhere.';
  else el.innerHTML=`<span class="key k1"></span>You asked <b>${num(c.need)}</b> place${c.need>1?'s':''}. <span class="key k2"></span><b>${num(c.fore)}</b> more ${c.fore===1?'is':'are'} settled, though nobody chose ${c.fore===1?'it':'them'}. <span class="nb"><span class="key k3"></span>${c.open?`<b>${num(c.open)}</b> could</span> still be otherwise.`:`Nothing</span> is left open: <b>${Math.round(100*c.fore/n)}%</b> of this land was foregone.`}`;
  dirty=true;}
function stop(){if(running){cancelAnimationFrame(running);running=null;}}
function sweep(kind){ if(!F.counts().open||F.order.length)newField(); stop();
  const o=gaze(kind,N,N,rng(seed()));let p=0,t0=performance.now();const T=still?1:9000;
  const go=t=>{ // slow at first, when each look matters most
    const u=Math.min(1,(t-t0)/T),target=Math.ceil(kind==='walk'?u*o.length:Math.max(1,o.length**u));
    while(p<Math.min(target,o.length)){const i=o[p++];if(!F.isSettled(i)){F.ask(i);cur=i;}}
    read();running=p<o.length?requestAnimationFrame(go):null;};running=requestAnimationFrame(go);}
const map=$('#map'),rel=$('#relief');
const tone=(()=>{const a=[28,22,49],b=[120,110,168];return t=>`rgb(${a.map((v,i)=>Math.round(v+(b[i]-v)*t)).join()})`;})();
const tile=document.createElement('canvas');tile.width=tile.height=N;const tg=tile.getContext('2d');
function drawMap(){const[g,w]=fit(map),s=w/N;tg.clearRect(0,0,N,N);let a=1e9,b=-1e9;for(let i=0;i<F.n;i++)if(F.isSettled(i)){a=Math.min(a,F.lo[i]);b=Math.max(b,F.lo[i]);}
  const sp=Math.max(6,b-a);
  for(let i=0;i<F.n;i++){const x=i%N,y=(i/N)|0;if(F.isSettled(i))tg.fillStyle=tone((F.lo[i]-a)/sp);else{const u=shown.hi[i]-shown.lo[i];tg.fillStyle=`rgba(${C.mist},${Math.min(.95,.12+.2*Math.log2(1+u/2)/1.2)})`;}
    tg.fillRect(x,y,1,1);}
  g.imageSmoothingEnabled=false;g.drawImage(tile,0,0,w,w);
  g.fillStyle=C.mark;const m=Math.max(1.6,s*.46);if(F.order.length<1400||running)for(const i of F.order)if(F.asked[i]===1)g.fillRect((i%N+.5)*s-m/2,(((i/N)|0)+.5)*s-m/2,m,m);
  if(F.order.length>=1400&&!running)for(const i of F.order)if(F.asked[i]===1)g.fillRect((i%N+.5)*s-m/2.6,(((i/N)|0)+.5)*s-m/2.6,m/1.3,m/1.3);
  const h=hover>=0?hover:(document.activeElement===map?cur:-1);if(h>=0){g.strokeStyle=C.ink;g.lineWidth=2;g.strokeRect((h%N)*s-2,((h/N)|0)*s-2,s+4,s+4);}}
let geo;
function drawRelief(){const[g,w,h]=fit(rel);const sx=w*.80/(N-1),sk=w*.17/(N-1),sy=h*.40/(N-1);
  let a=0,b=0,any=false;for(const i of F.order){a=Math.min(a,F.lo[i]);b=Math.max(b,F.lo[i]);any=true;}
  const want=Math.min(h/170,h*.52/Math.max(22,b-a+6)*1),wm=(a+b)/2;zoom+=(want-zoom)*(still?1:.1);mid+=(wm-mid)*(still?1:.1);if(Math.abs(want-zoom)>.003||Math.abs(wm-mid)>.02)dirty=true;
  const X=(x,y)=>w*.015+x*sx+(N-1-y)*sk,Y=(x,y,v)=>h*.35+y*sy-(v-mid)*zoom;geo={X,Y,sx,sk,sy,w,h};
  const floor=Math.max(h*.14,(mid-a+4)*zoom);
  const cl=v=>Math.max(mid-95,Math.min(mid+95,v)),L=shown.lo,H=shown.hi,base=y=>h*.35+y*sy+floor;
  for(let y=0;y<N;y++){const o=y*N;let x=0;
    // land already settled
    while(x<N){if(!F.isSettled(o+x)){x++;continue;}let e=x;while(e+1<N&&F.isSettled(o+e+1))e++;
      const pad=x===e?.32:0,bt=base(y);g.beginPath();g.moveTo(X(x-pad,y),bt);for(let k=x;k<=e;k++){if(pad){g.lineTo(X(k-pad,y),Y(k,y,L[o+k]));g.lineTo(X(k+pad,y),Y(k,y,L[o+k]));}else g.lineTo(X(k,y),Y(k,y,L[o+k]));}
      g.lineTo(X(e+pad,y),bt);g.closePath();g.fillStyle=C.land;g.fill();
      if(y&&F.isSettled(o+e-N)&&!pad){const k=e;g.beginPath();g.moveTo(X(k,y),Y(k,y,L[o+k]));g.lineTo(X(k,y-1),Y(k,y-1,L[o+k-N]));g.lineTo(X(k,y-1),base(y-1));g.lineTo(X(k,y),bt);g.fill();}
      if(!pad){g.beginPath();for(let k=x;k<=e;k++)g[k===x?'moveTo':'lineTo'](X(k,y),Y(k,y,L[o+k]));g.strokeStyle=C.line;g.lineWidth=1;g.stroke();}
      x=e+1;}
    // what is still possible
    let s=0;while(s<N){if(F.isSettled(o+s)){s++;continue;}let e=s;while(e+1<N&&!F.isSettled(o+e+1))e++;const p=Math.max(0,s-1),q=Math.min(N-1,e+1);
      g.beginPath();for(let k=p;k<=q;k++)g[k===p?'moveTo':'lineTo'](X(k,y),Y(k,y,cl(H[o+k])));for(let k=q;k>=p;k--)g.lineTo(X(k,y),Y(k,y,cl(L[o+k])));g.closePath();
      g.fillStyle=`rgba(${C.mist},.055)`;g.fill();
      g.strokeStyle=`rgba(${C.mist},.5)`;g.lineWidth=.8;for(const Z of[H,L]){g.beginPath();for(let k=p;k<=q;k++)g[k===p?'moveTo':'lineTo'](X(k,y),Y(k,y,cl(Z[o+k])));g.stroke();}
      s=e+1;}
    g.fillStyle=C.mark;const r=F.order.length>900?1.5:F.order.length>200?2:3;for(let k=0;k<N;k++)if(F.asked[o+k]===1){g.beginPath();g.arc(X(k,y),Y(k,y,L[o+k]),r,0,7);g.fill();}
  }
  if(hover>=0){const x=hover%N,y=(hover/N)|0;g.strokeStyle=C.ink;g.lineWidth=2;const p=Y(x,y,cl(H[hover])),q=Y(x,y,cl(L[hover]));g.beginPath();g.moveTo(X(x,y),p-5);g.lineTo(X(x,y),q+5);g.stroke();}}
const at=(e,cv)=>{const b=cv.getBoundingClientRect();return Math.min(N-1,Math.max(0,Math.floor((e.clientX-b.left)/b.width*N)))+N*Math.min(N-1,Math.max(0,Math.floor((e.clientY-b.top)/b.height*N)));};
// In the relief, pick the column whose foot-line passes nearest the pointer at mid height.
const atR=e=>{const b=rel.getBoundingClientRect(),px=e.clientX-b.left,py=e.clientY-b.top;let best=0,bd=1e18;for(let i=0;i<F.n;i++){const x=i%N,y=(i/N)|0,c=F.lo[i]===-Infinity?0:Math.max(-95+mid,Math.min(95+mid,(F.lo[i]+F.hi[i])/2));const dx=geo.X(x,y)-px,dy=geo.Y(x,y,c)-py,d=dx*dx+dy*dy;if(d<bd){bd=d;best=i;}}return best;};
const describe=i=>{if(F.lo[i]===-Infinity)return'Any height is possible here.';const n=(F.hi[i]-F.lo[i])/2+1;return n===1?(F.asked[i]===1?`You asked here: height ${F.lo[i]}.`:`Height ${F.lo[i]}. ${F.asked[i]?'It was foregone before you asked.':'Foregone: nobody has looked here.'}`):`${n} heights are still possible here, from ${F.lo[i]} to ${F.hi[i]}.`;};
function click(i){stop();const[h,was]=look(i);cur=i;$('#where').textContent=was?describe(i):`The land says ${h<0?'−'+-h:h}.`;const l=letters.find(l=>l.dataset.r<3);if(l)sharpen(l);read();}
for(const[cv,f]of[[map,e=>at(e,map)],[rel,atR]]){cv.style.touchAction='manipulation';
  cv.addEventListener('pointermove',e=>{if(e.pointerType==='touch')return;const i=f(e);if(i!==hover){hover=i;dirty=true;if(!running)$('#where').textContent=describe(i);}});
  cv.addEventListener('pointerleave',()=>{hover=-1;dirty=true;});cv.addEventListener('click',e=>click(f(e)));}
map.addEventListener('keydown',e=>{const d={ArrowLeft:-1,ArrowRight:1,ArrowUp:-N,ArrowDown:N}[e.key];if(d){e.preventDefault();const x=cur%N;if((d===-1&&!x)||(d===1&&x===N-1))return;const c=cur+d;if(c>=0&&c<F.n){cur=c;$('#where').textContent=describe(c);dirty=true;}}else if(e.key==='Enter'||e.key===' '){e.preventDefault();click(cur);}});
map.addEventListener('focus',()=>dirty=true);map.addEventListener('blur',()=>dirty=true);
document.querySelectorAll('[data-g]').forEach(b=>b.addEventListener('click',()=>sweep(b.dataset.g)));
$('#fresh').addEventListener('click',()=>newField());$('#keepers').addEventListener('change',()=>newField());

/* ---------- the accusation ---------- */
const M=241,BUD=40;const st=$('#strip');let G,score=[0,0],sz=2,sm=0,gd=true,ghost=0;
function deal(s){const sd=s??seed(),r=rng(sd);const there=r()<.5,by=r()<.5?'walk':r()<.5?'survey':'wander';
  G={there,by,L:new Land(M,1,'toss',sd,there?invent(M,1,by,(sd^0x2545f491)>>>0):null),left:BUD,cur:120,last:-1,done:false,hover:-1,lo:new Float64Array(M).fill(-240),hi:new Float64Array(M).fill(240)};
  sz=1.6;sm=0;ghost=0;$('#say').textContent='';$('#vthere').disabled=$('#vmade').disabled=true;tell();}
function tell(){$('#left').textContent=(G.done?'':`${G.left} look${G.left===1?'':'s'} left`)+(score[1]?`${G.done?'':'. '}Right ${score[0]} of ${score[1]}`:'');$('#next').className=G.done?'main':'';gd=true;}
function peek(i){if(G.done||!G.left||i<0||i>=M||G.L.isSettled(i)){if(!G.done&&G.L.isSettled(i))G.last=i;return;}G.L.ask(i);G.left--;G.last=i;if(BUD-G.left>=2)$('#vthere').disabled=$('#vmade').disabled=false;tell();if(!G.left)$('#say').textContent='No looks left. Which was it?';}
function walkTo(i){while(G.last>=0&&G.last!==i&&G.left&&!G.done){peek(G.last+Math.sign(i-G.last));}}
function judge(sayThere){if(G.done)return;G.done=true;$('#vthere').disabled=$('#vmade').disabled=true;const ok=sayThere===G.there;score[1]++;if(ok)score[0]++;
  const how={walk:'who walked it end to end',survey:'who surveyed it from afar',wander:'who looked about at random'}[G.by];
  $('#say').textContent=(ok?'You’re right. ':'No. ')+(G.there?`It was there. It had been made up long ago, for an earlier visitor ${how}. The rest of it is showing now.`:'It was being made up for you. There is nothing under the mist to show.');tell();}
function drawStrip(){const[g,w,h]=fit(st);const px=10,s=(w-2*px)/(M-1),L=G.L;let a=0,b=0;const pins=G.done&&G.there?[...L.truth]:L.order.map(i=>L.lo[i]);for(const v of pins){a=Math.min(a,v);b=Math.max(b,v);}
  const want=Math.min(s*1.05,2.4*Math.max(1,h/400),h*.84/Math.max(20,b-a)),wm=(a+b)/2;const e=still?1:.12;sz+=(want-sz)*e;sm+=(wm-sm)*e;if(Math.abs(want-sz)>.002||Math.abs(wm-sm)>.05)gd=true;
  const X=i=>px+i*s,Y=v=>h/2-(v-sm)*sz;
  g.font='500 13px Commissioner';g.textBaseline='middle';const stp=[10,20,50,100].find(k=>k*sz>34)||100;for(let v=Math.ceil((sm-h/2/sz)/stp)*stp;v<sm+h/2/sz;v+=stp){g.strokeStyle='rgba(28,22,49,.22)';g.lineWidth=1;g.beginPath();g.moveTo(0,Y(v));g.lineTo(w,Y(v));g.stroke();}
  g.save();g.beginPath();g.rect(0,0,w,h);g.clip();
  g.beginPath();for(let i=0;i<M;i++)g[i?'lineTo':'moveTo'](X(i),Y(G.hi[i]));for(let i=M-1;i>=0;i--)g.lineTo(X(i),Y(G.lo[i]));g.closePath();g.fillStyle=`rgba(${C.mist},.72)`;g.fill();g.strokeStyle=`rgb(${C.mist})`;g.lineWidth=1.5;g.stroke();
  if(G.done&&G.there){ghost=Math.min(1,ghost+(still?1:.02));if(ghost<1)gd=true;g.beginPath();const n=Math.floor(ghost*(M-1));for(let i=0;i<=n;i++)g[i?'lineTo':'moveTo'](X(i),Y(L.truth[i]));g.strokeStyle=C.ink;g.lineWidth=2;g.setLineDash([5,4]);g.stroke();g.setLineDash([]);}
  g.strokeStyle=C.land;g.lineWidth=3.5;g.lineJoin='round';for(let i=0;i<M;){if(!L.isSettled(i)){i++;continue;}let e2=i;while(e2+1<M&&L.isSettled(e2+1))e2++;if(e2>i){g.beginPath();for(let k=i;k<=e2;k++)g[k===i?'moveTo':'lineTo'](X(k),Y(L.lo[k]));g.stroke();}i=e2+1;}
  for(const i of L.order){g.beginPath();g.arc(X(i),Y(L.lo[i]),Math.max(2.6,Math.min(5,s)),0,7);g.fillStyle=C.mark;g.fill();g.strokeStyle=C.ink;g.lineWidth=1.3;g.stroke();}
  const c=G.hover>=0?G.hover:document.activeElement===st?G.cur:-1;if(c>=0&&!G.done){g.strokeStyle=C.ink;g.lineWidth=1.5;g.beginPath();g.moveTo(X(c),0);g.lineTo(X(c),h);g.stroke();}
  g.restore();
  if(!L.order.length){g.fillStyle=C.ink;g.font='400 24px Redaction';g.textAlign='center';g.fillText(w<560?'Nothing has been asked yet':'Nothing has been asked. It could be any lawful land.',w/2,h/2);g.textAlign='left';}
  else{g.fillStyle=C.ink;for(let v=Math.ceil((sm-h/2/sz)/stp)*stp;v<sm+h/2/sz;v+=stp){const y=Y(v);if(y>12&&y<h-6)g.fillText(String(v).replace('-','−'),2,y-9);}}}
const si=e=>{const b=st.getBoundingClientRect();return Math.max(0,Math.min(M-1,Math.round((e.clientX-b.left-10)/(b.width-20)*(M-1))));};
let down=false,x0=0,drag=false;st.style.touchAction='pan-y';
st.addEventListener('pointerdown',e=>{down=true;drag=false;x0=e.clientX;st.setPointerCapture(e.pointerId);G.start=si(e);});
st.addEventListener('pointermove',e=>{const i=si(e);if(e.pointerType!=='touch'||down){G.hover=i;gd=true;}if(down&&!G.done){if(!drag&&Math.abs(e.clientX-x0)>5){drag=true;peek(G.start);G.last=G.start;}if(drag)walkTo(i);}});
st.addEventListener('pointerup',e=>{if(down&&!drag){peek(si(e));G.cur=si(e);}down=false;if(e.pointerType==='touch'){G.hover=-1;gd=true;}});st.addEventListener('pointercancel',()=>{down=false;G.hover=-1;gd=true;});
st.addEventListener('pointerleave',()=>{if(!down){G.hover=-1;gd=true;}});
st.addEventListener('keydown',e=>{const d={ArrowLeft:-1,ArrowRight:1}[e.key];if(d){e.preventDefault();if(e.shiftKey){if(!G.L.isSettled(G.cur))peek(G.cur);G.last=G.cur;}G.cur=Math.max(0,Math.min(M-1,G.cur+d));if(e.shiftKey)walkTo(G.cur);gd=true;}else if(e.key==='Enter'){e.preventDefault();peek(G.cur);}});
st.addEventListener('focus',()=>gd=true);st.addEventListener('blur',()=>gd=true);
$('#vthere').onclick=()=>judge(true);$('#vmade').onclick=()=>judge(false);$('#next').onclick=()=>deal();

/* ---------- frame loop ---------- */
function ease(sh,L,cap){let mv=false;for(let i=0;i<L.n;i++)for(const k of['lo','hi']){let t=L[k][i];if(t===Infinity)t=cap;else if(t===-Infinity)t=-cap;const d=t-sh[k][i];if(d){if(still||Math.abs(d)<.05)sh[k][i]=t;else{sh[k][i]+=d*.2;}mv=true;}}return mv;}
function frame(){if(ease(shown,F,90))dirty=true;if(dirty){dirty=false;drawRelief();drawMap();}
  if(ease(G,G.L,240))gd=true;if(gd){gd=false;drawStrip();}requestAnimationFrame(frame);}
addEventListener('resize',()=>{dirty=gd=true;});document.fonts?.ready.then(()=>{gd=dirty=true;});

/* ---------- charts ---------- */
function chart(sel,o){const f0=$(sel).clientWidth-36,sm0=f0<440,W=sm0?Math.max(280,f0):560,Hh=sm0?300:370,m={l:46,r:o.r||20,t:14,b:46},f=$(sel);const sx=v=>m.l+(o.fx(v)-o.fx(o.x[0]))/(o.fx(o.x[1])-o.fx(o.x[0]))*(W-m.l-m.r),sy=v=>Hh-m.b-(o.fy(v)-o.fy(o.y[0]))/(o.fy(o.y[1])-o.fy(o.y[0]))*(Hh-m.t-m.b);
  let s=`<svg viewBox="0 0 ${W} ${Hh}" role="img" aria-label="${o.alt}">`;
  for(const[v,t]of o.yt)s+=`<line x1="${m.l}" x2="${W-m.r}" y1="${sy(v)}" y2="${sy(v)}" stroke="#c9c5da"/><text class="t" x="${m.l-8}" y="${sy(v)+4}" text-anchor="end">${t}</text>`;
  for(const[v,t]of o.xt)s+=`<text class="t" x="${sx(v)}" y="${Hh-m.b+20}" text-anchor="middle">${t}</text>`;
  s+=`<text class="t" x="${(W-m.r+m.l)/2}" y="${Hh-4}" text-anchor="middle">${sm0&&o.xs||o.xl}</text>`;
  for(const l of o.lines){s+=`<path d="${l.p.map((q,i)=>(i?'L':'M')+sx(q[0]).toFixed(1)+' '+sy(q[1]).toFixed(1)).join('')}" fill="none" stroke="${l.c}" stroke-width="${l.w||2.4}" stroke-linejoin="round" ${l.d?`stroke-dasharray="${l.d}"`:''}/>`;if(l.t)s+=`<text x="${sx(l.at[0])+(l.dx||0)}" y="${sy(l.at[1])+(l.dy||0)}" text-anchor="${l.a||'start'}">${l.t}</text>`;}
  s+=`<line class="x" y1="${m.t}" y2="${Hh-m.b}" stroke="${C.ink}" stroke-width="1" opacity="0"/></svg>`;f.insertAdjacentHTML('beforeend',s+'<div class="tip"></div>');
  const svg=f.querySelector('svg'),tip=f.querySelector('.tip'),cx=svg.querySelector('.x');
  svg.addEventListener('pointermove',e=>{const b=svg.getBoundingClientRect(),ux=(e.clientX-b.left)/b.width*W;const xs=o.grid;let k=xs[0];for(const v of xs)if(Math.abs(sx(v)-ux)<Math.abs(sx(k)-ux))k=v;
    cx.setAttribute('x1',sx(k));cx.setAttribute('x2',sx(k));cx.setAttribute('opacity',.5);tip.innerHTML=o.tip(k);tip.style.opacity=1;const tx=b.left-f.getBoundingClientRect().left+sx(k)/W*b.width;tip.style.left=Math.max(4,Math.min(tx+12,f.clientWidth-tip.offsetWidth-4))+'px';tip.style.top='56px';});
  svg.addEventListener('pointerleave',()=>{tip.style.opacity=0;cx.setAttribute('opacity',0);});}
const pc=v=>v==null?'':(v*100).toFixed(1)+'%';
const col=['#1c1631','#b8430b','#2b62b8'];
chart('#c1',{alt:'Share of places that must be asked against size of land. On foot 100%. Land already there about 72%. Made up and surveyed falls to 4.7% at 134 million. Made up and wandered falls to 20% at 2048.',
 x:[2,2**27],y:[.04,1.15],fx:Math.log,fy:Math.log,yt:[[1,'100%'],[.5,'50%'],[.2,'20%'],[.1,'10%'],[.05,'5%']],xt:[[2**4,'16'],[2**10,'1,024'],[2**16,'65,536'],[2**22,'4 million']],xl:'Places in the land',
 lines:[{p:[[2,1],[2**27,1]],c:col[0],t:'Made up, on foot',at:[2**27,1],a:'end',dy:19},{p:DATA.there.map(d=>[d[0],d[1]]),c:col[0],d:'2 5',t:'Already there, from afar',at:[2**27,.7175],a:'end',dy:19},
  {p:DATA.survey,c:col[1],t:'Made up, from afar',at:[2**18,.1036],dx:12,dy:-8},{p:DATA.wander,c:col[2],t:'Made up, at random',at:[2**11,.203],dx:10,dy:-6}],
 grid:DATA.survey.map(d=>d[0]),tip:k=>`<b>${num(k)} places</b><br>From afar: ${pc(DATA.survey.find(d=>d[0]===k)?.[1])}${DATA.wander.find(d=>d[0]===k)?`<br>At random: ${pc(DATA.wander.find(d=>d[0]===k)[1])}`:''}<br>Already there: ${pc(DATA.there.find(d=>d[0]===k)?.[1])}`});
const free=v=>{let b=9;for(let p=-.99;p<2;p+=.002)b=Math.min(b,p+v**p+(1-v)**p-1);return b;};
const vs=[];for(let v=.03;v<=.5001;v+=.01)vs.push(+v.toFixed(2));const act=v=>{const d=DATA.gaze;for(let i=1;i<d.length;i++)if(v<=d[i][0]+1e-9){const[a,b]=[d[i-1],d[i]];return a[1]+(b[1]-a[1])*(v-a[0])/(b[0]-a[0]);}return free(v);};
chart('#c2',{alt:'Growth exponent against fraction. The true curve has a minimum of 0.796 near 0.11 and rises on both sides; the simple formula keeps falling below 0.16.',
 x:[0,.5],y:[.62,.93],fx:v=>v,fy:v=>v,yt:[[.65,'0.65'],[.7,'0.70'],[.75,'0.75'],[.8,'0.80'],[.85,'0.85'],[.9,'0.90']],xt:[[0,'0'],[.1,'0.1'],[.2,'0.2'],[.3,'0.3'],[.4,'0.4'],[.5,'halfway']],r:34,xl:'Where you look first, as a fraction of the way across',xs:'First look, as a fraction of the way across',
 lines:[{p:vs.map(v=>[v,free(v)]),c:col[0],d:'2 5',t:'My formula',at:[.075,.722],dx:14,dy:8},{p:[...DATA.gaze,...vs.filter(v=>v>.15).map(v=>[v,free(v)])],c:col[1],t:'What happens',at:[.3,.883],dx:-6,dy:-12,a:'end'}],
 grid:vs,tip:v=>`<b>${v.toFixed(2)} of the way</b><br>Growth: L<sup>${act(v).toFixed(3)}</sup><br>Formula: L<sup>${free(v).toFixed(3)}</sup>`});
$('#price tbody').innerHTML=DATA.price.map(r=>`<tr><td>${r[0]}</td><td>${(100*r[1]).toFixed(1)}%</td><td>${num(+(+r[2]).toPrecision(2))}</td></tr>`).join('');
$('#data').innerHTML='<thead><tr><th>Places</th><th>Made up, from afar</th><th>Made up, at random</th><th>Already there, from afar</th></tr></thead><tbody>'+DATA.survey.map(([k,v])=>`<tr><td>${num(k)}</td><td>${pc(v)}</td><td>${pc(DATA.wander.find(d=>d[0]===k)?.[1])}</td><td>${pc(DATA.there.find(d=>d[0]===k)?.[1])}</td></tr>`).join('')+'</tbody>';

/* ---------- four places ---------- */
{let tally;const zero=()=>({n:0,a:0,b:0});tally={made:zero(),there:zero()};
 // all six lawful squares, corners in cyclic order
 const six=[];for(const p of[-1,1])for(const q of[-1,1])for(const u of[-1,1])if(p+q+u===1||p+q+u===-1)six.push([0,p,p+q,p+q+u]);
 const go=k=>{const t=tally[k];for(let j=0;j<200;j++){const s=(Math.random()*4)|0,d=Math.random()<.5?1:3,at=[0,1,2,3].map(i=>(s+d*i)%4),cell=[0,1,3,2];let L;
   if(k==='made')L=new Land(2,2,'toss',seed());else{const f=six[(Math.random()*six.length)|0],tr=new Float64Array(4);cell.forEach((c,i)=>tr[c]=f[i]);L=new Land(2,2,'toss',1,tr);}
   const h=at.map(i=>L.ask(cell[i]));t.n++;if(h[0]===h[2])t.a++;if(h[1]===h[3])t.b++;}
  for(const q of['a','b']){const v=t[q]/t.n;$(`#${k}-${q} i`).style.width=100*v+'%';$(`#${k}-${q} b`).textContent=Math.round(100*v)+'%';}
  $(`#${k}-n`).textContent=`${num(t.n)} squares walked`;};
 document.querySelectorAll('[data-sq]').forEach(b=>b.addEventListener('click',()=>go(b.dataset.sq)));}

/* ---------- begin ---------- */
const url=new URLSearchParams(location.search);
newField(+url.get('seed')||20261225);{const o=gaze('survey',N,N,rng(4));for(const i of o.slice(0,7))F.ask(i);read();}
deal(+url.get('strip')||undefined);frame();
window.__alibi={get F(){return F},get G(){return G},deal,sweep,newField};
