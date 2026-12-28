# deneme: mattan sonra şahı kaçırmayı dene + geçmişten "Buradan oyna"
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:100]);h=h.replace(a,b)
r('function tap(i){if(','''/* ---- mattan sonra: şahı kaçırmayı dene ----
   Şaha dokununca gidebileceği kareler rakip taşınki gibi kırmızı noktayla görünür. Kareye dokununca şah oraya gider, o kareyi tutan taş gelip şahı kırar, tahta mat haline döner. Yeni deneme yine şaha dokunarak başlar */
let mtS=false,mtN=0,mtA=false;const mtOk=()=>!!G&&G.over&&G.why==="mat"&&vi<0&&!inRv()&&KEEPS()&&!$("game").hidden&&check(G.s)&&!legal(G.s).length&&!(G.fxT>Date.now())&&!document.querySelector(".fxc"),
 mtQ=()=>{const s=G.s,k=kingAt(s,s.t),me=s.p[k]>0;return dests(s,k).filter(i=>!s.p[i]||s.p[i]>0!==me)},
 mtW=i=>{const s=cloneS(G.s),t=s.t,k=kingAt(s,t);make(s,k*64+i);const A=[...s.p.keys()].filter(j=>s.p[j]&&s.p[j]>0!==(t===0)&&dests(s,j).includes(i)),d=j=>Math.hypot(j%s.N-i%s.N,(j/s.N|0)-(i/s.N|0));A.sort((a,b)=>(Math.abs(s.p[a])===2)-(Math.abs(s.p[b])===2)||d(a)-d(b));return{s1:s,k,j:A[0]}};
function mtPaint(){const s=G.s;mtA=false;paint($("board"),s,{flip:flip(),sel:kingAt(s,s.t),tg:mtQ(),red:true})}
function mtEnd(){if(!mtS)return;mtS=mtA=false;mtN++}
async function mtTry(i){mtA=true;const g=G,id=++mtN,el=$("board"),z=ms=>new Promise(r=>setTimeout(r,ms)),ok=()=>G===g&&id===mtN&&mtS,{s1,k,j}=mtW(i),N=s1.N,f=flip()?-1:1,D1=250,D2=330,kv=G.s.p[k],kf=G.s.s[k];if(j===undefined)return;
 const sl=(e,a,b,d)=>calm?0:e?.animate([{transform:`translate(${f*(a%N-b%N)*60}px,${f*((a/N|0)-(b/N|0))*60}px)`},{transform:"none"}],{duration:d,easing:"cubic-bezier(.35,.1,.25,1)"});
 const P=n=>el.querySelector(`[data-p="${n}"]`),kg=()=>{const G2=document.createElementNS("http://www.w3.org/2000/svg","g");G2.setAttribute("transform",P(i).getAttribute("transform"));G2.setAttribute("pointer-events","none");return G2};
 paint(el,s1,{flip:flip()});el.insertBefore(P(i),el.querySelector(".ov"));sl(P(i).firstElementChild,k,i,D1);tock(0);await z(D1+170);if(!ok())return;
 const s2=cloneS(s1);make(s2,j*64+i);paint(el,s2,{flip:flip()});const G2=kg();G2.innerHTML=`<g>${disc(kv,s1.s[i])}</g>`;const H=P(i);el.insertBefore(H,el.querySelector(".ov"));el.insertBefore(G2,H);sl(H.firstElementChild,j,i,D2);await z(D2*.86);if(!ok())return;
 G2.innerHTML=U.ch?`<g>${disc(kv,s1.s[i])}</g>`:["bkl","bkr"].map(c=>`<g class="h"><g clip-path="url(#${c})">${disc(kv,s1.s[i])}</g></g>`).join("");const d=460;
 [...G2.children].forEach((e,n)=>e.animate([{transform:"none",opacity:1},{transform:`translate(${n?34:-34}px,${n?-6:-2}px) rotate(${n?26:-26}deg)`,opacity:1,offset:.45},{transform:`translate(${n?46:-46}px,${n?26:30}px) rotate(${n?58:-58}deg)`,opacity:0}],{duration:d,easing:"cubic-bezier(.15,.7,.4,1)",fill:"forwards"}));
 if(!calm){const p=6;$("wrap").animate([0,-1,.8,-.55,.3,0].map((v,n)=>({transform:`translate(${v*p}px,${(n%2?.6:-.4)*v*p}px)`})),{duration:300,easing:"linear"})}
 buzz([60,30,40]);tone(170,48,.36,.3,0,"sine");tone(520,190,.08,.14,.01);
 await z(900);if(ok())draw()}
function mtTap(i){if(!mtS&&!mtOk())return false;const s=G.s,k=kingAt(s,s.t);if(i===k){if(!mtS||mtA){mtS=true;mtN++;tock(0);mtPaint()}return true}if(!mtS)return false;if(mtA)return true;if(mtQ().includes(i))mtTry(i);else draw();return true}
/* ---- geçmişteki bir andan bota karşı devam et: puansız, asıl maç değişmez ---- */
const frOk=()=>!!G&&G.over&&vi>=0&&vi<G.hist.length&&!inRv()&&KEEPS()&&!G.arch&&G.gate===undefined&&legal(G.hist[vi].s).length>0;
function frGo(){if(!frOk())return;const o=G,n=vi,s=cloneS(o.start),H=o.hist.slice(0,n).map(h=>h.m),two=o.mode==="two";park();run++;auw++;G={mode:"ai",fr:1,lv:o.mode==="ai"?o.lv:auto(),me:two?o.hist[n].s.t:o.me,rated:false,rnd:false,free:true,code:"",tc:null,clk:null,s,start:cloneS(s),hist:[],over:false,seen:{},wait:true};
 for(const m of H){G.hist.push({s:cloneS(G.s),m,c:null});make(G.s,m);const q=sig(G.s);G.seen[q]=(G.seen[q]||0)+1}G.wait=false;G.tick=G.mt=Date.now();fresh();$("ttl").textContent="Buradan oyna";busy=G.s.t!==G.me;save();draw();tip(`Buradan bota karşı devam ediyorsun, seviye ${G.lv+1}. Puansız`);if(busy)think()}
/* tahtanın altındaki tek düğme: mat konumunda şahın hamleleri, geçmişte "Buradan oyna" */
function frUI(){const b=$("frm"),on=!!G&&G.over&&KEEPS()&&!G.arch&&!inRv()&&G.why!=="iptal"&&G.hist.length>1,K=on&&vi<0&&G.why==="mat";b.hidden=!on||G.gate!==undefined&&!K&&vi<0;b.classList.toggle("off",on&&!K&&!frOk());const q=K?"k":"f";if(b.dataset.q!==q){b.dataset.q=q;b.innerHTML=`<i><svg viewBox="0 0 24 24" aria-hidden="true"><path d="${K?"M4 17.500V8l4.300 4L12 6l3.700 6L20 8v9.500z":"M8 5.500v13l10.500-6.500z"}"/></svg></i><span>${K?"Şahın hamlelerini göster":"Buradan oyna"}</span>`}}
$("frm").onclick=()=>{if($("frm").dataset.q==="k"){if(mtOk()&&!(mtS&&!mtA)){mtS=true;mtN++;tock(0);mtPaint();tip("Bir kareye dokun, orayı tutan taşı gör")}return}if(!frOk())return tip("Önce Önceki ile istediğin hamleye geri git");frGo()};
function tap(i){if(mtTap(i))return;if(''')
r('let fxR=0;function draw(a){','let fxR=0;function draw(a){mtEnd();frUI();')
r('vi=-1;if(why2!=="mat")draw();arts(e);','vi=-1;if(why2!=="mat")draw();else frUI();arts(e);')
r('if(G.arch||!KEEPS()||!G.hist.length)return;G.id','if(G.arch||G.fr||G.demo||!KEEPS()||!G.hist.length)return;G.id')
r('if(G&&!G.wait&&!G.arch&&KEEP.includes(G.mode))U.cur=','if(G&&!G.wait&&!G.arch&&!G.demo&&KEEP.includes(G.mode))U.cur=')
r('#rvq{display:grid;','#game:not(.rv) #dock:has(#frm:not([hidden])){flex-wrap:wrap}#game:not(.rv) #dock #frm{order:9;flex:1 0 100%;margin:0}#game:not(.rv) #dock:has(#frm:not([hidden])) [data-n="-"]{margin-left:0}#dock #frm.off{color:#77828a;background:#262d36!important;box-shadow:none!important}#dock #frm[data-q=f] svg{fill:currentColor;stroke:none}#rvq{display:grid;')
r('<div id="dock"><div id="nav">','<div id="dock"><button id="frm" hidden></button><div id="nav">')
# hazır mat: /test/#mat
r('const inv=()=>{','''let matN=Math.random()*3|0;const matD=()=>{const D=[["Z6gcfdehiffefghihggiigghihglkllihkjlog000",[2132,468,1812,4032,1612,524,1676,12,4057,4045,1282,578,4040,4065,2205,219,514,1763,1884,4066]],["Z6geaeehgffefghghhihhihhghglkllghkkmkg000",[1744,595,1683,528,4047,663,1612,275,2008,1231,1562,1044,2203,4067,1698,1307,2075,4052,2138,2274,1683,4045]],["Z6hdeceigfeffghggiggggigghgllklgikokjh000",[1809,593,2192,1104,1734,1041,1686,1110,391,135,4062,463,1946,525,1693,4050,2131,851,1879,983,1633,4046,2010,1182,2075,1436]]],[st,L]=D[matN++%D.length],s=decP(st);park();run++;auw++;G={mode:"ai",demo:1,fr:1,lv:2,me:0,rated:false,rnd:false,free:true,code:"",tc:null,clk:null,s,start:cloneS(s),hist:[],over:false,seen:{},wait:true};for(const m of L.slice(0,-1)){G.hist.push({s:cloneS(G.s),m,c:null});make(G.s,m)}G.wait=false;G.tick=G.mt=Date.now();fresh();$("ttl").textContent="Mat denemesi";busy=true;draw();const g=G;setTimeout(()=>{if(G!==g)return;const m=L.at(-1),s0=doMove(m);turn(m,s0)},1300)};
 const inv=()=>{if(SAT&&location.hash==="#mat"){history.replaceState(null,"",location.pathname);return setTimeout(matD,60)}''')
open('page.html','w').write(h)
