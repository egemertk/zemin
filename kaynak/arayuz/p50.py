# deneme: mattan sonra şahı kaçırmayı dene + geçmişten "Buradan oyna"
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:100]);h=h.replace(a,b)
r('function tap(i){if(','''/* ---- mattan sonra: şahı kaçırmayı dene ----
   Şaha dokununca kaçabileceği kareler kızarır. Kareye dokununca şah oraya gider, o kareyi tutan taş gelip şahı kırar, tahta mat haline döner */
let mtS=false,mtN=0,mtT=0;const mtOk=()=>!!G&&G.over&&G.why==="mat"&&vi<0&&!inRv()&&KEEPS()&&!$("game").hidden&&check(G.s)&&!legal(G.s).length&&!(G.fxT>Date.now())&&!document.querySelector(".fxc"),
 mtQ=()=>{const s=G.s,k=kingAt(s,s.t),me=s.p[k]>0;return dests(s,k).filter(i=>!s.p[i]||s.p[i]>0!==me)},
 mtW=i=>{const s=cloneS(G.s),t=s.t,k=kingAt(s,t);make(s,k*64+i);const A=[...s.p.keys()].filter(j=>s.p[j]&&s.p[j]>0!==(t===0)&&dests(s,j).includes(i)),d=j=>Math.hypot(j%s.N-i%s.N,(j/s.N|0)-(i/s.N|0));A.sort((a,b)=>(Math.abs(s.p[a])===2)-(Math.abs(s.p[b])===2)||d(a)-d(b));return{s1:s,k,j:A[0]}};
function mtRed(L,on){for(const i of L){const g=$("board").querySelector(`[data-i="${i}"]`);if(!g)continue;const e=document.createElementNS("http://www.w3.org/2000/svg","g");e.innerHTML='<rect x="-29.300" y="-29.300" width="58.600" height="58.600" rx="4" fill="#e2301a" opacity=".62"/><rect x="-27" y="-27" width="54" height="54" rx="3" fill="none" stroke="#ff9a80" stroke-width="2.500" opacity=".9"/>';e.setAttribute("pointer-events","none");g.append(e);if(on&&!calm)e.animate([{opacity:0},{opacity:1}],{duration:180,easing:"ease-out"})}}
function mtPaint(on){const s=G.s;paint($("board"),s,{flip:flip(),sel:kingAt(s,s.t)});mtRed(mtQ(),on)}
function mtEnd(){if(!mtS)return;mtS=false;mtN++}
async function mtTry(i,F){const g=G,id=++mtN,el=$("board"),z=ms=>new Promise(r=>setTimeout(r,ms)),ok=()=>G===g&&id===mtN&&mtS,{s1,k,j}=mtW(i),N=s1.N,f=flip()?-1:1,fast=!!F,D1=fast?90:210,D2=fast?130:270,kv=G.s.p[k],kf=G.s.s[k];if(j===undefined)return;
 const sl=(e,a,b,d)=>calm?0:e?.animate([{transform:`translate(${f*(a%N-b%N)*60}px,${f*((a/N|0)-(b/N|0))*60}px)`},{transform:"none"}],{duration:d,easing:"cubic-bezier(.35,.1,.25,1)"});
 const P=n=>el.querySelector(`[data-p="${n}"]`),kg=()=>{const G2=document.createElementNS("http://www.w3.org/2000/svg","g");G2.setAttribute("transform",P(i).getAttribute("transform"));G2.setAttribute("pointer-events","none");return G2};
 paint(el,s1,{flip:flip()});el.insertBefore(P(i),el.querySelector(".ov"));sl(P(i).firstElementChild,k,i,D1);if(!fast)tock(0);await z(D1+(fast?20:90));if(!ok())return;
 const s2=cloneS(s1);make(s2,j*64+i);paint(el,s2,{flip:flip()});const G2=kg();G2.innerHTML=`<g>${disc(kv,s1.s[i])}</g>`;const H=P(i);el.insertBefore(H,el.querySelector(".ov"));el.insertBefore(G2,H);sl(H.firstElementChild,j,i,D2);await z(D2*.86);if(!ok())return;
 G2.innerHTML=U.ch?`<g>${disc(kv,s1.s[i])}</g>`:["bkl","bkr"].map(c=>`<g class="h"><g clip-path="url(#${c})">${disc(kv,s1.s[i])}</g></g>`).join("");const d=fast?260:430;
 [...G2.children].forEach((e,n)=>e.animate([{transform:"none",opacity:1},{transform:`translate(${n?34:-34}px,${n?-6:-2}px) rotate(${n?26:-26}deg)`,opacity:1,offset:.45},{transform:`translate(${n?46:-46}px,${n?26:30}px) rotate(${n?58:-58}deg)`,opacity:0}],{duration:d,easing:"cubic-bezier(.15,.7,.4,1)",fill:"forwards"}));
 if(!calm){const p=fast?3:6;$("wrap").animate([0,-1,.8,-.55,.3,0].map((v,n)=>({transform:`translate(${v*p}px,${(n%2?.6:-.4)*v*p}px)`})),{duration:fast?160:300,easing:"linear"})}
 buzz(fast?28:[60,30,40]);tone(170,48,fast?.2:.36,fast?.16:.3,0,"sine");tone(520,190,.08,.14,.01);
 await z(fast?190:620);if(ok()&&!F)mtPaint()}
async function mtAll(){if(!mtOk())return;const g=G;mtS=true;const b=$("bwr").getBoundingClientRect();if(b.top<0)scrollTo({top:Math.max(0,scrollY+b.top-70),behavior:calm?"auto":"smooth"});const L=mtQ();for(const i of L){const n=mtN+1;await mtTry(i,1);if(G!==g||mtN!==n||!mtS)return}mtEnd();draw()}
function mtTap(i){if(!mtOk()&&!mtS)return false;if(!mtOk()){mtEnd();return false}const s=G.s,k=kingAt(s,s.t);if(!mtS){if(i!==k)return false;mtS=true;mtN++;tock(0);mtPaint(1);return true}
 if(i===k||!dests(s,k).includes(i)){mtEnd();draw();return true}if(mtQ().includes(i))mtTry(i);return true}
/* ---- geçmişteki bir andan bota karşı devam et: puansız, asıl maç değişmez ---- */
const frOk=()=>!!G&&G.over&&vi>=0&&vi<G.hist.length&&!inRv()&&KEEPS()&&!G.arch&&G.gate===undefined&&legal(G.hist[vi].s).length>0;
function frGo(){if(!frOk())return;const o=G,n=vi,s=cloneS(o.start),H=o.hist.slice(0,n).map(h=>h.m),two=o.mode==="two";park();run++;auw++;G={mode:"ai",fr:1,lv:o.mode==="ai"?o.lv:auto(),me:two?o.hist[n].s.t:o.me,rated:false,rnd:false,free:true,code:"",tc:null,clk:null,s,start:cloneS(s),hist:[],over:false,seen:{},wait:true};
 for(const m of H){G.hist.push({s:cloneS(G.s),m,c:null});make(G.s,m);const q=sig(G.s);G.seen[q]=(G.seen[q]||0)+1}G.wait=false;G.tick=G.mt=Date.now();fresh();$("ttl").textContent="Buradan oyna";busy=G.s.t!==G.me;save();draw();tip(`Buradan bota karşı devam ediyorsun, seviye ${G.lv+1}. Puansız`);if(busy)think()}
$("frm").onclick=frGo;
function tap(i){if(mtTap(i))return;if(''')
r('let fxR=0;function draw(a){','let fxR=0;function draw(a){mtEnd();$("frm").hidden=!frOk();')
r('if(k==="miss")return missGo();','if(k==="mts")return mtAll();if(k==="miss")return missGo();')
r('vi=-1;if(why2!=="mat")draw();arts(e);','if(why2==="mat"&&KEEPS())$("ewhy").insertAdjacentHTML("afterend",\'<div id="mtr"><span>Şaha dokun, kaçırmayı dene</span><button data-e="mts">Göster</button></div>\');vi=-1;if(why2!=="mat")draw();arts(e);')
r('if(G.arch||!KEEPS()||!G.hist.length)return;G.id','if(G.arch||G.fr||G.demo||!KEEPS()||!G.hist.length)return;G.id')
r('if(G&&!G.wait&&!G.arch&&KEEP.includes(G.mode))U.cur=','if(G&&!G.wait&&!G.arch&&!G.demo&&KEEP.includes(G.mode))U.cur=')
r('<p id="say" role="status"></p><div id="end"','<button id="frm" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.500v13l10.500-6.500z"/></svg>Buradan oyna</button><p id="say" role="status"></p><div id="end"')
r('#rvq{display:grid;','#mtr{display:flex;align-items:center;justify-content:space-between;gap:12px;font-size:14.500px;color:#dfe5ec}#end #mtr button{min-height:36px;padding:4px 15px;border-radius:18px;font-size:14px;flex:none}#frm{display:flex;align-items:center;justify-content:center;gap:7px;justify-self:center;margin:0 auto;min-height:40px;padding:6px 18px;border-radius:20px;font-size:15px;font-weight:650}#frm[hidden]{display:none}#frm svg{width:18px;height:18px;fill:currentColor}#rvq{display:grid;')
# hazır mat: /test/#mat
r('const inv=()=>{','''const matD=()=>{const s=decP("Z6gcfdehiffefghihggiigghihglkllihkjlog000"),L=[2132,468,1812,4032,1612,524,1676,12,4057,4045,1282,578,4040,4065,2205,219,514,1763,1884,4066];park();run++;auw++;G={mode:"ai",demo:1,fr:1,lv:2,me:0,rated:false,rnd:false,free:true,code:"",tc:null,clk:null,s,start:cloneS(s),hist:[],over:false,seen:{},wait:true};for(const m of L.slice(0,-1)){G.hist.push({s:cloneS(G.s),m,c:null});make(G.s,m)}G.wait=false;G.tick=G.mt=Date.now();fresh();$("ttl").textContent="Mat denemesi";busy=true;draw();const g=G;setTimeout(()=>{if(G!==g)return;const m=L.at(-1),s0=doMove(m);turn(m,s0)},1300)};
 const inv=()=>{if(SAT&&location.hash==="#mat"){history.replaceState(null,"",location.pathname);return setTimeout(matD,60)}''')
open('page.html','w').write(h)
