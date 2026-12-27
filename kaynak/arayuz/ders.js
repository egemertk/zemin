const E=require('./t1.js'),fs=require('fs'),B=new E.Brain,D={};for(const f of['A','B','C','D'])try{const j=JSON.parse(fs.readFileSync('gen'+f+'.json'));for(const k in j)(D[k]??=[]).push(...j[k])}catch{}
const dec=c=>{const m=/^Z(\d)([a-o]+)(\d)(\d)(\d)$/.exec(c),q=[...m[2]].map(x=>x.charCodeAt(0)-97);return{N:+m[1],p:Int8Array.from(q,x=>(x/3|0)-2),s:Int8Array.from(q,x=>x%3),h:[+m[3],+m[4]],t:0}};
D.m1.push(...D.m1a||[]);const srt=k=>D[k].sort((a,b)=>a[3]-b[3]);
const ok=(k,x)=>{const s=dec(x[0]);if(k[0]==='m'){const n=+k[1];for(let j=1;j<n;j++)if(E.mateIn(s,j).length)return false;const A=E.mateIn(s,n,true);return A.length===1&&A[0]===x[1][0]}
 const R=B.go(s,6,2600,900).slice().sort((a,b)=>b.v-a.v),v=R[0].v;if(v>19000||!x[1].includes(R[0].m))return false;const nx=R.find(r=>!x[1].includes(r.m));return v-nx.v>=48&&x[1].every(m=>R.find(r=>r.m===m).v>=v-60)};
const out={},take=(o,k,n,from=0,rev)=>{const L=srt(k).slice();if(rev)L.reverse();out[o]=[];const step=Math.max(1,Math.floor(L.length/(n*1.6)));const idx=[...L.keys()].sort((a,b)=>(a%step)-(b%step)||a-b);for(const i of idx){if(out[o].length>=n)break;if(used.has(L[i][0]))continue;if(ok(k,L[i])){used.add(L[i][0]);out[o].push(L[i])}}out[o].sort((a,b)=>rev?a[3]-b[3]:a[3]-b[3])},used=new Set;
const Q=process.argv[2]?+process.argv[2]:6;
for(const k of['bedava','sahal','m1','kac','koru','catal','acarak','takas','indircatal','eniyid','kurtul','eniyi'])take(k,k,k==='eniyi'?8:Q);
take('m2b','m2',Q,0,true);take('m2','m2',Q);take('m3b','m3',Q,0,true);take('m3','m3',Q);
fs.writeFileSync('ders.json',JSON.stringify(out));console.log(Object.entries(out).map(([k,l])=>k+':'+l.length+'/'+(D[k]||D[k.slice(0,2)]).length).join(' '));
