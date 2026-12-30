const E=require('./t1.js'),fs=require('fs'),B=new E.Brain;const seed=process.argv[2],end=Date.now()+process.argv[3]*1000,out={1:[],2:[],3:[]};
while(Date.now()<end){const N=7,s=E.setup(N,seed+Math.random(),false);let last=-9;for(let k=0;k<110;k++){const L=E.legal(s);if(!L.length)break;
 if(k>10&&k-last>5){const R=B.go(s,4,400);const mv=R[0].v;if(mv>19900){const n=(20000-mv+1)>>1;if(n<4){const t=Date.now();let short=0;for(let j=1;j<n;j++)if(E.mateIn(s,j).length)short=1;const A=short?[]:E.mateIn(s,n,true);
   if(A.length===1){const m=A[0],cap=s.p[m&63]?1:0,drop=(m>>6)===63?1:0;const c=E.cloneS(s);E.make(c,m);const chk=E.check(c)?1:0;out[n].push({s:E.cloneS(s),m,cap,drop,chk,L:L.length,rep:E.legal(c).length});last=k}}}}
 const m=E.pickMove(B,s,Math.random()<.5?2:3);E.make(s,m)}}
const enc=o=>{let{p,s,h,t}=o.s,C=p.length;let P=[...p],S=[...s];if(t){P=P.reverse().map(x=>-x);S.reverse();h=[h[1],h[0]]}return[P.map(x=>"kr.TK"[x+2]).join(""),S.join(""),h[0],h[1],o.cap,o.drop,o.chk,o.L,o.rep]};
fs.writeFileSync('pz'+seed+'.json',JSON.stringify(Object.fromEntries(Object.entries(out).map(([n,l])=>[n,l.map(enc)]))));console.log(seed,Object.entries(out).map(([n,l])=>n+':'+l.length).join(' '));
