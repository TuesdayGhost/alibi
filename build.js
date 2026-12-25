// node build.js  -> alibi.html (single file, works offline)
const fs=require('fs'),p=f=>__dirname+'/'+f,rd=f=>fs.readFileSync(p(f),'utf8');
const face=(n,f,x='')=>`@font-face{font-family:"${n}";src:url(data:font/woff2;base64,${fs.readFileSync(p('src/fonts/'+f)).toString('base64')}) format("woff2");font-display:block;${x}}`;
const fonts=[face('Redaction','redaction-latin-400-normal.woff2'),face('Redaction','redaction-latin-400-italic.woff2','font-style:italic;'),face('Redaction 35','redaction-35-latin-400-normal.woff2'),face('Redaction 70','redaction-70-latin-400-normal.woff2'),face('Redaction 100','redaction-100-latin-400-normal.woff2'),face('Commissioner','commissioner-latin-wght-normal.woff2','font-weight:100 900;')].join('\n');
const rows=f=>rd('lab/'+f).split('\n').filter(l=>l&&l[0]!=='#').map(l=>l.trim().split(/\s+/).map(Number));
const survey=rows('survey.txt').map(r=>[r[1],r[2]]),wander=rows('wander.txt').map(r=>[r[0],r[1]]);
// land already there, midpoint gaze, both ends level: P(interval of l unsettled) from hypergeometric counts, exact
const lf=[0];const lg=n=>{while(lf.length<=n&&lf.length<4e6)lf.push(lf[lf.length-1]+Math.log(lf.length));return lf[n];};
const lc=(n,k)=>k<0||k>n?-Infinity:lg(n)-lg(k)-lg(n-k);
const there=survey.map(([L])=>{const E=Math.min(L,2**16);let s=0;for(let l=2;l<=E;l*=2){const pf=l===E?0:2*Math.exp(lc(E-l,E/2)-lc(E,E/2));s+=(1-pf)/l;}return[L,s];});
const gaze=rd('lab/gaze_curve.txt').split('\n').filter(l=>/^v=/.test(l)).map(l=>[+l.match(/v=([\d.]+)/)[1],+l.match(/exponent ([\d.]+)/)[1]]).filter(r=>r[0]<=.15).sort((a,b)=>a[0]-b[0]);
const price=rd('lab/caught.txt').split('\n').map(l=>l.split(' ')).filter(r=>r[0]==='64'&&r[1]!=='inf').map(r=>[+r[1],+r[2],+r[3]]);
const out=rd('src/page.html').replace('/*FONTS*/',()=>fonts).replace('/*CORE*/',()=>rd('land.js')).replace('/*DATA*/',()=>JSON.stringify({survey,wander,there,gaze,price})).replace('/*APP*/',()=>rd('src/app.js'));
fs.writeFileSync(p('alibi.html'),out);console.log('alibi.html',(out.length/1024|0)+' KB','there:',there[5],there[26]);
