const E=require('./t1.js'),fs=require('fs'),B=new E.Brain,{legal,check,cloneS,make,mateIn,kingAt,dests}=E;const seed=process.argv[2],end=Date.now()+process.argv[3]*1000;
const DROP=63,out={},LIM=+process.argv[4]||14,add=(k,o)=>{(out[k]??=[]).length<LIM*3&&out[k].push(o)};
const flip=s=>{const c=cloneS(s);if(c.t){c.p=Int8Array.from([...c.p].reverse(),x=>-x);c.s=Int8Array.from([...c.s].reverse());c.h=[c.h[1],c.h[0]];c.t=0}return c};
const enc=s=>"Z"+s.N+[...s.p].map((v,i)=>"abcdefghijklmno"[(v+2)*3+s.s[i]]).join("")+s.h[0]+s.h[1]+s.t;
const aft=(s,m)=>{const c=cloneS(s);make(c,m);return c};
/* v taraf t: i karesine saldiran taslar */
const att=(s,i,t)=>{const L=[];for(let j=0;j<s.p.length;j++){const p=s.p[j];if(!p||(p>0?0:1)!==t)continue;const a=s.p[i];s.p[i]=t?1:-1;const d=dests(s,j).includes(i);s.p[i]=a;if(d&&j!==i)L.push(j)}return L};
const men=(s,t)=>[...s.p.keys()].filter(i=>s.p[i]===(t?-1:1));
const hang=(s,t)=>men(s,t).filter(i=>att(s,i,1-t).length&&!att(s,i,t).length);
const seen=new Set;
while(Date.now()<end){const s=E.setup(6,seed+Math.random(),false);let last=-9;for(let k=0;k<90;k++){const L=legal(s);if(!L.length)break;
 if(k>5&&k-last>3){const f=flip(s),R=B.go(f,5,420,700).slice().sort((a,b)=>b.v-a.v);if(R.length>7){const v0=R[0].v,win=v0>19900;let tag=null,acc=null;const LL=legal(f);
  if(win){const n=(20000-v0+1)>>1;if(n<=3){let sh=0;for(let j=1;j<n;j++)if(mateIn(f,j).length)sh=1;const A=sh?[]:mateIn(f,n,true);if(A.length===1){const m=A[0],c=aft(f,m),ck=check(c),cap=f.p[m&63];if(n===1)tag=cap?"m1a":"m1";else if(n===2)tag=!ck&&!cap?"m2s":"m2";else tag="m3";acc=A}}}
  else{const G=R.filter(r=>r.v>=v0-28),nx=R[G.length];if(G.length<=3&&nx&&v0-nx.v>=70){const m=G[0].m,fr=m>>6,to=m&63,c=aft(f,m),cap=f.p[to]===-1,dr=fr===DROP,all=g=>G.every(r=>g(r.m,aft(f,r.m)));acc=G.map(r=>r.m);const hg=hang(f,0),inC=check(f);
   const thr=(()=>{const q=cloneS(f);q.t=1;return !inC&&mateIn(q,1).length>0})();
   if(inC){const kk=kingAt(f,0),ch=att(f,kk,1);if(all((m)=>ch.includes(m&63)))tag="sahal";else if(all(m=>m>>6===DROP))tag="sahkap"}
   else if(thr&&G.length<=2){const bad=LL.filter(x=>mateIn(aft(f,x),1).length).length;if(bad>LL.length*.6&&!cap)tag="kurtul"}
   else if(all((m,c)=>f.p[m&63]===-1&&!att(c,m&63,1).length)&&LL.some(x=>f.p[x&63]===-1&&att(aft(f,x),x&63,1).length))tag="bedava";
   else if(cap&&all((m,c)=>f.p[m&63]===-1&&att(c,m&63,1).length>0))tag="takas";
   else if(!cap){const un=(c,x)=>c.p[x]===-2||!att(c,x,1).length;
    const fork=(m,c)=>{const t=m&63;if(c.p[t]!==1||f.p[t]||att(c,t,1).length)return false;return dests(c,t).filter(x=>c.p[x]<0&&un(c,x)).length>=2};
    if(all((m,c)=>m>>6!==DROP&&check(c)&&!att(c,kingAt(c,1),0).includes(m&63)))tag="acarak";
    else if(!dr&&all((m,c)=>m>>6!==DROP&&fork(m,c)))tag="catal";else if(dr&&all((m,c)=>m>>6===DROP&&fork(m,c)))tag="indircatal";
    else if(hg.length===1&&all((m,c)=>m>>6===hg[0]&&!att(c,m&63,1).length))tag="kac";
    else if(hg.length===1&&all((m,c)=>m>>6!==hg[0]&&c.p[hg[0]]===1&&!hang(c,0).length))tag="koru";
    else if(G.length===1&&v0-nx.v>=110)tag=dr?"eniyid":"eniyi"}}}
  if(tag){const e=enc(f);if(!seen.has(e)){seen.add(e);last=k;let w=null;if(!win){const m=acc[0];w=v0-R.find(r=>!acc.includes(r.m)).v}add(tag,[e,acc,w,LL.length])}}}}
 make(s,E.pickMove(B,s,Math.random()<.5?1:Math.random()<.5?2:3))}}
fs.writeFileSync('gen'+seed+'.json',JSON.stringify(out));console.log(seed,Object.entries(out).map(([n,l])=>n+':'+l.length).join(' '));
