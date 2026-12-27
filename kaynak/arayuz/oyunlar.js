/* ana ekranda oynanan kayitli maclar */
const E=require('./t1.js'),B=new E.Brain;const mk=()=>Array.from({length:5},()=>"ABCDEFGHJKLMNPRSTUVYZ23456789"[Math.random()*29|0]).join(""),A="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_";const out=[];
while(out.length<24){const s=E.setup(6,mk(),true),st=[...s.p].map((v,i)=>"abcdefghijklmno"[(v+2)*3+s.s[i]]).join(""),L=[];let drop=0;for(let k=0;k<44;k++){const m=E.pickMove(B,s,3);if(m<0)break;if(m>>6===63)drop++;L.push(m);E.make(s,m);if(!E.legal(s).length)break;if(s.h[0]>5||s.h[1]>5)break}if(L.length>=24&&drop>=2)out.push(st+L.map(x=>A[x>>6]+A[x&63]).join(""))}
require('fs').writeFileSync('oyunlar.json',JSON.stringify(out));console.log(out.length,JSON.stringify(out).length)
