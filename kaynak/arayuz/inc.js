/* ---- inceleme: her hamle oynandıkça ayrı bir işçide değerlendirilir, sonuç maçla birlikte saklanır ---- */
const RWN=Math.max(1,Math.min(4,(navigator.hardwareConcurrency||2)-1)),RP=[];let rQ=[],rOn=0;
function rwk(){const w={busy:false};try{w.w=new Worker(URL.createObjectURL(new Blob([$("engine").textContent+"\n"+JOB],{type:"text/javascript"})))}catch{return null}w.w.onmessage=e=>{const f=w.cb;w.cb=null;w.busy=false;f?.(e.data.r);rPump()};return w}
/* en iyi üç hamle ile oynanan hamle yeter, gerisi saklanmaz */
const slim=(L,m)=>{const T=L.slice(0,3),p=L.find(x=>x[0]===m);if(p&&!T.includes(p))T.push(p);return T.map(x=>[x[0],x[1]])};
function rPump(){while(rQ.length){let w=RP.find(x=>!x.busy);if(!w&&RP.length<rOn){w=rwk();if(!w){rQ=[];return}RP.push(w)}if(!w||RP.filter(x=>x.busy).length>=rOn)return;const j=rQ.shift();if(j.h.L){j.done?.();continue}w.busy=true;w.cb=L=>{if(L)j.h.L=slim(L,j.h.m);j.done?.()};w.w.postMessage({id:1,k:"review",s:j.h.s,a:{ms:j.ms,m:j.h.m,nx:null}})}}
/* maç sırasında: tek işçi, kısa süre; zayıf telefonda atlanır */
function rNote(h){if(!KEEPS()||(navigator.hardwareConcurrency||2)<4)return;rOn=Math.max(rOn,1);rQ.push({h,ms:260,done:rAuto});rPump()}
function rAuto(){if(G?.over&&!G.rv&&KEEPS()&&G.hist.length>1&&G.hist.every(h=>h.L))rFin()}
/* oynanan hamlenin puanı bir sonraki konumun sonucuyla düzeltilir; sınıflar buradan çıkar */
function rFin(){const H=G.hist,n=H.length,one=v=>v>MATE-100?v-1:v<100-MATE?v+1:v,mix=(v,p)=>Math.abs(p)>MATE-100?p:p<v-60?p+60:p>v+60?p-60:v,L=H.map(h=>h.L.map(x=>[...x]));
 for(let i=n-2;i>=0;i--){const P=L[i].find(x=>x[0]===H[i].m);if(P&&Math.abs(P[1])<MATE-100){P[1]=mix(P[1],one(-L[i+1][0][1]));L[i].sort((a,b)=>b[1]-a[1])}}
 if(G.end0)L[n]=G.end0;const rv={L,T:[],on:false,V:null};H.forEach((h,i)=>rv.T.push(grade(h.s,h.m,L[i],rv.T[i-1])));G.rv=rv;const m=G.id&&PAST.find(x=>x.id===G.id);if(m){m.acc=[acc(0),acc(1)];m.rv=rPack(L.slice(0,n));pastSave();accPush()}}
const n64=(v,k)=>{let s="";for(let i=k-1;i>=0;i--)s+=A64[Math.floor(v/64**i)&63];return s},u64=s=>[...s].reduce((a,c)=>a*64+A64.indexOf(c),0);
const rPack=L=>L.map(l=>l.length+l.map(x=>n64(x[0],2)+n64(Math.max(0,Math.min(262143,Math.round(x[1])+131072)),3)).join("")).join("");
function rOpen(t,H){if(typeof t!=="string")return false;let i=0;const o=[];for(const h of H){const k=+t[i++];if(!(k>0&&k<5)||i+k*5>t.length)return false;const L=[];for(let j=0;j<k;j++,i+=5)L.push([u64(t.slice(i,i+2)),u64(t.slice(i+2,i+5))-131072]);if(k===1&&legal(h.s).length>1||L.some(x=>!Number.isFinite(x[1])))return false;o.push(L)}if(i!==t.length)return false;H.forEach((h,j)=>h.L=o[j]);return true}
/* düğmeye basınca: eksik hamleler bütün işçilerle tamamlanır, ilerleme pencerede görünür */
let rJob=0;function rStop(){rJob++;rQ=[];if($("rvd").open)$("rvd").close()}
async function review(){if(!G||G.hist.length<2)return tip("İncelemek için en az iki hamle gerekli");if(G.rv)return openRev();auw++;const g=G,id=++rJob,H=g.hist,need=H.filter(h=>!h.L);if(need.length){const bar=p=>{$("rvp").style.transform=`scaleX(${p})`;$("rvt").textContent=`${H.length} hamlenin ${Math.round(p*H.length)} tanesi hazır`};let d=H.length-need.length;bar(d/H.length);$("rvd").showModal();rOn=RWN;rQ=[];
  await new Promise(ok=>{let k=need.length;for(const h of need)rQ.push({h,ms:260,done:()=>{if(id!==rJob)return ok();bar(++d/H.length);if(!--k)ok()}});rPump();const iv=setInterval(()=>{if(id!==rJob){clearInterval(iv);ok()}},200)});rOn=1;if(id!==rJob||g!==G)return;if(!H.every(h=>h.L)){rStop();return tip("İnceleme tamamlanamadı, tekrar dene")}}
 if(!g.rv)rFin();if($("rvd").open)$("rvd").close();openRev()}
$("rvx").onclick=rStop;$("rvd").addEventListener("cancel",e=>{e.preventDefault();rStop()});
