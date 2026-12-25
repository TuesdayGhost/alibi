// node build.js -> life.html (single file, works offline). Needs lab/page-data.json from `node lab/page_data.js`.
const fs=require('fs'),p=f=>__dirname+'/'+f,rd=f=>fs.readFileSync(p(f),'utf8');
const face=(n,f,x)=>`@font-face{font-family:"${n}";src:url(data:font/woff2;base64,${fs.readFileSync(p('src/fonts/'+f)).toString('base64')}) format("woff2");font-display:block;${x}}`;
const fonts=[face('Grenze Gotisch','grenze-gotisch-latin-wght-normal.woff2','font-weight:100 900'),...[400,500,700].map(w=>face('Alegreya Sans',`alegreya-sans-latin-${w}-normal.woff2`,'font-weight:'+w)),face('Alegreya Sans','alegreya-sans-latin-400-italic.woff2','font-style:italic')].join('\n');
fs.writeFileSync(p('life.html'),rd('src/page.html').replace('/*FONTS*/',()=>fonts).replace('/*CORE*/',()=>rd('life.js')).replace('/*DATA*/',()=>rd('lab/page-data.json')).replace('/*APP*/',()=>rd('src/app.js')));console.log('life.html built');
