# 6 kişilik testin kararları: ilk hamle/iptal, geri tuşu, şah kırılması, inceleme okları, rövanş, sohbet, arkadaş onayı, geri alma satırı, ön hamle ayarı
import re
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]);h=h.replace(a,b)
X='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="2.600" stroke-linecap="round"/></svg>'
OKI='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.500l4.500 4.500L19 7.500" fill="none" stroke="currentColor" stroke-width="2.800" stroke-linecap="round" stroke-linejoin="round"/></svg>'
# --- css
r('#hl3{position:absolute;','''/* karar turu */
#tip{border:0;margin:0;inset:auto auto calc(16px + env(safe-area-inset-bottom,0px)) 50%}#tip.big{font-size:19px;padding:16px 26px;border-radius:28px;box-shadow:0 8px 24px #000a}
.clk.fst{display:inline-flex;align-items:center;gap:7px}.clk.fst::before{content:"İlk hamle";font-size:12.5px;font-weight:650;opacity:.85}.clk.fst.low{background:#c4301d!important;color:#fff!important}
#ubr{display:flex;justify-content:flex-end;padding:4px 6px 0;order:0}#ubr[hidden]{display:none}#ubt{display:flex;align-items:center;gap:8px;min-height:42px;padding:4px 16px;border-radius:21px;background:#0000;border:2px solid color-mix(in srgb,var(--c0),#fff 45%);color:color-mix(in srgb,var(--c0),#fff 72%);font-size:15px;font-weight:700}#ubt svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2.300;stroke-linecap:round;stroke-linejoin:round}#ubt:disabled{opacity:.38}
#mor{grid-template-columns:1fr 1.25fr!important}
#rvq{display:grid;grid-template-columns:1fr 1fr;gap:10px 22px;padding:14px;border-radius:22px;background:#0c0e1366}#rvq b{grid-column:1/-1;font-size:17px;text-align:center}#end #rvq button{min-height:50px;border-radius:22px;display:flex;align-items:center;justify-content:center;gap:8px;font-size:17px;font-weight:750;background:#ffffff1f}#end #rvq .main{background:linear-gradient(#8fd46a,#4f9433)!important;color:#0f1d08}#rvq svg{width:20px;height:20px}
#chb{display:flex;align-items:center;gap:12px;margin-top:12px}#chb p{flex:1;margin:0!important}#choff{display:flex;align-items:center;gap:7px;flex:none;min-height:40px;padding:4px 13px;font-size:14px}#choff svg{width:20px;height:20px}#chq button:disabled,#chf button:disabled{opacity:.5}
.okl{display:flex;flex-wrap:wrap;align-items:center;gap:6px 14px;margin-top:10px;font-size:14px;color:#c9d3d8}.okl span{display:flex;align-items:center;gap:6px}.okl svg{width:24px;height:12px;fill:none;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}#note .okl button{margin-left:auto;border-radius:17px}#note .okl button[aria-pressed=true]{background:#7a3527;color:#fff}#note h2 .pc{width:34px;height:34px;flex:none}
#bkd{border-radius:30px;background:linear-gradient(#2d3642,#1b2028)}#bkd p{margin:8px 0 16px;font-size:16px;line-height:1.4}#bkd button{width:100%;min-height:54px;border-radius:24px;font-size:17px;font-weight:750;border:0;background:linear-gradient(#475464,#313b47)}#bkd .main{background:linear-gradient(#ffdc86,#e9a828);color:#2a1b02;margin-bottom:12px}
.fxr{position:absolute;inset:0;z-index:4;pointer-events:none;border-radius:6px;opacity:0}
#freq .fr button:not(.main){min-height:42px;padding:4px 14px;margin-left:8px}
@media(max-width:759px) and (max-height:819px){#game:not(.rv) #side:has(#ubr:not([hidden])) #cyc span:last-child{display:none}#game:not(.rv) #side:has(#ubr:not([hidden])){gap:9px!important}#ubr{padding-top:0}#game:not(.rv) #side:has(#ubr:not([hidden])) #cyc{padding:6px 8px}}
@media(max-width:759px){#game:not(.rv) #side:has(#nb:not([hidden])) #cyc{display:none}#game:not(.rv):has(#ubr:not([hidden])) #wrap{max-width:min(560px,max(296px,calc(100svh - 392px)))}}
#hl3{position:absolute;''')
# --- kirik sah
r('<linearGradient id="gt"','<clipPath id="bkl"><path d="M-40-40H3L-4-15L5-4L-4 7L3 40H-40z"/></clipPath><clipPath id="bkr"><path d="M40-40H3L-4-15L5-4L-4 7L3 40H40z"/></clipPath><linearGradient id="gt"')
r('function disc(v,k){','''/* yenilen şah kendi renginde kalır: disk ortadan çatlar, satranç şahı devrilir */
const TPL="translate(-3 3) rotate(76)",brk=(v,k)=>{if(U.ch)return`<ellipse cx="2" cy="13" rx="24" ry="8" fill="#0006"/><g class="tpl" transform="${TPL}">${man(v,k).replace(/^<ellipse[^>]*>/,"")}</g>`;const d=disc(v,k),c=PCS[v>0?0:1];return`<g class="bL" transform="translate(-3.5 0) rotate(-7)"><g clip-path="url(#bkl)">${d}</g></g><g class="bR" transform="translate(4 1.5) rotate(9)"><g clip-path="url(#bkr)">${d}</g></g><path d="M-2 21l5 1-2 4zM5-24l4 2-4 2z" fill="${c[1]||c[0]}" stroke="#0005"/>`};
function disc(v,k){''')
r('${disc(o.fell===i?-p:p,k)}','${o.fell===i?brk(p,k):disc(p,k)}')
r('if(G.fell!==undefined&&!vw&&!rv0){o.fell=kingAt(s,G.fell);o.chk=-1}','if(V&&V.s&&check(s)&&!legal(s).length){o.fell=kingAt(s,s.t);o.chk=-1}else if(G.fell!==undefined&&!V&&n===G.hist.length){o.fell=kingAt(s,G.fell);o.chk=-1}')
r('if(ok()){draw();g.fxT=Date.now()+(calm?0:1700);mateFx(t,why==="mat"||soft?1:.55)}g.fell=t;if(calm)draw()},wait);d+=calm?100:1250}','g.fell=t;if(ok()){draw();mateFx(t,why==="mat"||soft?1:.55)}},wait);d+=calm?100:900}')
i=h.index('/* vuruş: kazananın şahı gökten iner');j=h.index('$("end").onclick=e=>{')
h=h[:i]+r'''/* mat: şah titrer, çatlar ya da devrilir, parçalar saçılır, kırmızı ışık bir kez yanıp söner. Dokununca biter, düğmeleri bekletmez */
let fxEnd=null;function mateFx(t,pw=1){fxEnd?.();const el=$("board"),k=kingAt(pos(),t),E=el.querySelector(`[data-p="${k}"]`),H=E?.querySelector(".mn"),full=pw>.8;if(!H)return;H.innerHTML=brk(t?-2:2,pos().s[k]);buzz(full?[60,40,140]:60);if(calm)return;
 const A=[],an=(e,f,o)=>e&&A.push(e.animate(f,{fill:"backwards",...o})),D=full?260:40,X=[],R=Math.random;
 if(full)an(H.parentNode,[0,-2,2,-3,3,0].map(x=>({transform:`translateX(${x}px)`})),{duration:D});
 const o={duration:full?420:520,delay:D,easing:"cubic-bezier(.2,.9,.3,1)"};an(H.querySelector(".bL"),[{transform:"none"},{transform:"translate(-6px,-1px) rotate(-12deg)",offset:.45},{transform:"translate(-3.5px,0px) rotate(-7deg)"}],o);an(H.querySelector(".bR"),[{transform:"none"},{transform:"translate(7px,1px) rotate(14deg)",offset:.45},{transform:"translate(4px,1.5px) rotate(9deg)"}],o);
 an(H.querySelector(".tpl"),[{transform:"none",easing:"cubic-bezier(.6,0,.9,.5)"},{transform:"translate(-3px,3px) rotate(80deg)",offset:.6},{transform:"translate(-3px,3px) rotate(70deg)",offset:.78},{transform:"translate(-3px,3px) rotate(76deg)"}],{duration:640,delay:D});
 setTimeout(()=>fxEnd===fin&&boom(full?.7:.3),D+(U.ch?330:0));
 if(full){const g=document.createElementNS("http://www.w3.org/2000/svg","g"),C=PCS[t?1:0];g.setAttribute("transform",E.getAttribute("transform"));g.setAttribute("pointer-events","none");g.innerHTML=Array.from({length:22},(_,i)=>{const z=2+R()*4.5;return`<path d="M${-z} ${-z*.6}L${z*.8} ${-z}L${z*.5} ${z}z" fill="${i%5?C[i%3?0:2]:"#f0b93a"}" opacity="0"/>`}).join("");el.append(g);X.push(g);
  for(const e of g.children){const a=R()*6.283,v=30+R()*62,x=Math.cos(a)*v,y=Math.sin(a)*v*.7-24,w=(R()-.5)*900;an(e,[{transform:"none",opacity:1,easing:"cubic-bezier(.1,.7,.5,1)"},{transform:`translate(${x*.7}px,${y}px) rotate(${w*.6}deg)`,opacity:1,offset:.45,easing:"cubic-bezier(.5,0,.9,.6)"},{transform:`translate(${x}px,${y+58}px) rotate(${w}deg)`,opacity:0}],{duration:620+R()*280,delay:D+(U.ch?300:0),fill:"none"})}
  const f=document.createElement("div"),m=/([\d.]+) ([\d.]+)/.exec(E.getAttribute("transform")),S=pos().N*.6;f.className="fxr";f.style.background=`radial-gradient(circle at ${m[1]/S}% ${m[2]/S}%,#ff3b22cc,#ff3b2255 45%,#ff3b2200 85%)`;el.parentNode.append(f);X.push(f);an(f,[{opacity:0},{opacity:.9,offset:.25},{opacity:0}],{duration:720,delay:D,easing:"ease-out"})}
 const fin=fxEnd=()=>{if(fxEnd!==fin)return;fxEnd=null;removeEventListener("pointerdown",fin,true);for(const a of A)a.cancel();for(const x of X)x.remove()};addEventListener("pointerdown",fin,true);setTimeout(fin,full?1250:700)}
'''+h[j:]
r('v=K&&m.win>=0&&(p>0?0:1)!==m.win?-p:p;c.fillStyle=v>0?','L=K&&m.win>=0&&(p>0?0:1)!==m.win;c.fillStyle=p>0?')
r('c.arc(x+a/2,y+a/2,a*.19,0,7);c.fill()}}}\n','c.arc(x+a/2,y+a/2,a*.19,0,7);c.fill()}if(L){c.strokeStyle=COL[s.s[i]];c.lineWidth=Math.max(1.5,a*.11);c.beginPath();for(const[u,v]of[[.56,.04],[.42,.34],[.6,.5],[.42,.68],[.54,.96]])c.lineTo(x+a*u,y+a*v);c.stroke()}}}\n',h.count('c.arc(x+a/2,y+a/2,a*.19,0,7);c.fill()}}}\n'))
# --- ilk hamle ve iptal
r('const fmt=ms=>','/* ilk hamle geri sayımı: asıl saatler işlemez, 60 saniyede oynanmazsa maç iptal olur */\nconst fst=()=>{const g=ng();return g&&!g.over&&!g.wait&&g.hist.length<2?Math.max(0,Math.ceil(60-(Date.now()-(g.mt||=Date.now()))/1000)):-1},fmt=ms=>')
r('for(const e of document.querySelectorAll(".clk")){const t=+e.dataset.t,x=fmt(c[t]);if(e.textContent!==x)e.textContent=x;e.classList.toggle("low",c[t]<','const F=fst();for(const e of document.querySelectorAll(".clk")){const t=+e.dataset.t,f=F>=0&&G.s.t===t,x=f?String(F):fmt(c[t]);if(e.textContent!==x)e.textContent=x;e.classList.toggle("fst",f);e.classList.toggle("low",f?F<11:c[t]<')
r('<span class="clk" data-t="${t}">${fmt(c[t])}</span>','<span class="clk ${fst()>=0&&s.t===t?`fst ${fst()<11?"low":""}`:""}" data-t="${t}">${fst()>=0&&s.t===t?fst():fmt(c[t])}</span>')
r('G.hist.push({s:s0,m,c:k&&[...k]});','G.hist.push({s:s0,m,c:k&&[...k]});G.mt=Date.now();')
r('const left=Math.ceil(30-(now-g.mt)/1000);if(g.s.t===g.me){if(left<=0)return over(1-g.me,"ilk");t=`İlk hamleni ${left} saniye içinde yap, yoksa maçı kaybedersin.`;bad=left<11}else{if(left<-3&&(!RM?.echo||RM.echo()>g.mt+32500))return over(g.me,"ilk");t=`Rakibinin ilk hamlesi bekleniyor, ${Math.max(0,left)} sn.`}','const left=Math.ceil(60-(now-(g.mt||=now))/1000);if(g.s.t===g.me){if(left<=0){g.pt=pen();return over(-1,"iptal")}if(left<56){t=`${left} saniye içinde oynamazsan maç iptal.`;bad=left<11}}else{if(left<-3&&(!RM?.echo||RM.echo()>g.mt+62500))return over(-1,"iptal");if(left<56)t="Rakibinin ilk hamlesi bekleniyor."}')
r('if(left<=0)return over(mine?1-g.me:g.me,"kopma");','if(left<=0){if(first){if(mine)g.pt=pen(1);return over(-1,"iptal")}return over(mine?1-g.me:g.me,"kopma")}')
r('içinde dönmezse maç onun sayılır.`','içinde dönmezse maç ${first?"iptal olur":"onun sayılır"}.`')
r('içinde dönmezse maçı kazanırsın.`','içinde dönmezse ${first?"maç iptal olur":"maçı kazanırsın"}.`')
r('/* bağlantı bekçisi:','''/* maçı iptal ettiren oyuncuya bekleme: 2. seferde uyarı, 3. seferde 2 dk, sonra 5 dk, günde 6'dan çoksa 30 dk. Günde 3 kopma sayılmaz, arkadaş maçı hiç sayılmaz */
function pen(dc){const f=G.net.fid;if(f&&isFr(f))return"";const p=U.pn?.d===day()?{...U.pn}:{d:day(),n:0,k:0,w:0};U.pn=p;if(dc&&p.k<3){p.k++;return""}p.n++;const m=p.n<3?0:p.n===3?2:p.n>6?30:5;p.w=m?Date.now()+m*6e4:0;return p.n===2?" Bugün ikinci kez oldu, bir daha olursa yeni rakip için 2 dakika beklersin.":m?` Yeni rakip aramak için ${m} dakika beklemen gerekiyor.`:""}
const penW=()=>{const w=(U.pn?.w||0)-Date.now();return w>0&&w<181e4?Math.ceil(w/1000):0};
/* bağlantı bekçisi:''')
r('async function quick(bg){bg=bg===true;','async function quick(bg){bg=bg===true;if(penW()){if(!$("lobby").hidden||waiting()){closeNet();if(!$("lobby").hidden)openNew("net")}return tip(`İptal ettirdiğin maçlar yüzünden ${mss(penW())} sonra rakip arayabilirsin`)}')
r('const CLAIM=["pes",','const CLAIM=["iptal","pes",')
r('(R[1]==="bağ"||R[1]==="anlaşma")!==(R[0]<0))return;const[w,y]=R,me=G.me,mo=offNow(G);','["bağ","anlaşma","iptal"].includes(R[1])!==(R[0]<0))return;const[w,y]=R,me=G.me,mo=offNow(G);if(y==="iptal"&&!G.over){if(G.hist.length<2){if(G.s.t===me)G.pt=pen(mo);over(-1,y)}return}')
r('ilk:"İlk hamle 30 saniye içinde yapılmadı."','iptal:"İlk hamle yapılmadı, maç sayılmadı.",ilk:"İlk hamle zamanında yapılmadı."')
r('else ttl=w<0?"Berabere":w?"Siyah kazandı":"Beyaz kazandı";\n keepGame(r0);','else ttl=w<0?"Berabere":w?"Siyah kazandı":"Beyaz kazandı";\n const ip=why2==="iptal";if(ip){ttl="Maç iptal";x=G.pt||""}else keepGame(r0);')
r(' vi=-1;if(why2!=="mat")draw();arts(e);',' if(ip)e.querySelector(".btn").innerHTML=\'<button class="main" data-e="again">Yeniden oyna</button><button data-e="home">Ana menü</button>\';vi=-1;if(why2!=="mat")draw();arts(e);')
# --- sohbet
r('<button id="choff">Sohbeti kapat</button>','')
r('<p id="che" class="note" role="status"></p></dialog>','<div id="chb"><p id="che" class="note" role="status"></p><button id="choff"></button></div></dialog>')
r('Sohbet kapalı. Rakibinin yazdıkları sana gelmiyor.','Sohbet susturuldu. Rakibinin mesajları gizleniyor.')
r('$("choff").textContent=off?"Sohbeti aç":"Sohbeti kapat"','$("che").hidden=off;$("choff").innerHTML=`<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z"/>${off?\'<path d="M15.500 9a4 4 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/>\':\'<path d="M16 9.500l5 5M21 9.500l-5 5"/>\'}</svg>${off?"Sohbeti aç":"Sohbeti sustur"}`')
r('if(Date.now()-csT<1200){$("che").textContent="Biraz yavaş, tekrar dene.";return false}csT=Date.now();','if(Date.now()<cwU)return false;const cn=Date.now();cq=[...cq.filter(t=>cn-t<12000),cn];')
r('chKeep();chLook();pub();return true}','chKeep();chLook();pub();if(cq.length>2){cq=[];cwU=cn+5000;$("che").textContent="Art arda 3 mesaj attın, 5 saniye bekle.";chW()}return true}\nlet cq=[],cwU=0,cwT=0;function chW(){const s=Math.ceil((cwU-Date.now())/1000),b=$("chf").querySelector("button"),w=s>0;clearTimeout(cwT);b.disabled=w;b.textContent=w?`${s} sn`:"Gönder";for(const q of $("chq").children)q.disabled=w;if(w)cwT=setTimeout(chW,200);else $("che").textContent="Kötü sözler, linkler ve numaralar gizlenir."}')
r('CH.last=x[0];const t=censor(x[1]);','CH.last=x[0];cq=[];const t=censor(x[1]);')
# --- inceleme oklari
r('hue=t=>t===side0()?"yeşil":"kırmızı",HUE=t=>t===side0()?"#5fc04a":"#f0432c";','GRN="#5fc04a",GRY="#c9d2d8",RED="#ff5a40";')
r('w=mn(v),ok=` (${hue(c.t)} ${q>>6===DROP?"halka":"ok"})`;','w=mn(v),ok="";')
r('Daha iyisi ${hue(s.t)} ${best[0]','Daha iyisi yeşil ${best[0]')
i=h.index('function hints(s){');j=h.index('\n',i)
h=h[:i]+'''/* yeşil: en iyi hamle, gri: oynanan hamle, kesikli kırmızı: rakibin tehdidi (yalnızca düğmeyle). Anlamları hiç değişmez */
const thOk=x=>!!x.s&&!!x.nx?.length&&(!duel()||x.s.t===G.me);function hints(s){if(sel>=0||peek>=0)return null;const x=shown(),A=[],o=m=>[m>>6,m&63];if(!x.s)return x.nx?.length?[[...o(x.nx[0][0]),GRN,s.t]]:null;const b=x.L?.[0]?.[0]??x.m;if(b!==x.m)A.push([...o(x.m),GRY,x.s.t]);A.push([...o(b),GRN,x.s.t]);if(G.rv.th&&thOk(x))A.push([...o(x.nx[0][0]),RED,s.t,1]);return A}'''+h[j:]
r('const arrow=([a,b,c,sd])=>{','const arrow=([a,b,c,sd,da])=>{')
r('stroke-width="6" opacity="${op}"/></g>`','stroke-width="6" ${da?\'stroke-dasharray="9 9"\':""} opacity="${op}"/></g>`')
r('return`<path pointer-events="none" d="M${x1} ${y1}L${X} ${Y}M${X-ux*13','return`<path pointer-events="none" ${da?\'stroke-dasharray="9 14"\':""} d="M${x1} ${y1}L${X} ${Y}"  fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" opacity="${op}"/><path pointer-events="none" d="M${X-ux*13')
r('<span>${x.T?TY[x.T][1]:"Başlangıç"}${x.T?`<small>${esc(who(x.s.t))}</small>`:""}</span>','${x.T?`<svg class="pc" viewBox="-28 -28 56 56" aria-hidden="true">${disc(x.s.t?-1:1)}</svg>`:""}<span>${x.T?duel()&&!G.shared?x.s.t===G.me?"Senin hamlen":"Rakibin hamlesi":x.s.t?"Siyahın hamlesi":"Beyazın hamlesi":"Başlangıç"}${x.T?`<small>${TY[x.T][1]}</small>`:""}</span>')
r(' $("note").innerHTML=h;',''' const lg=(c,t)=>`<span><svg viewBox="0 0 24 12" stroke="${c}" aria-hidden="true"><path d="M2 6h18M15 2l5 4-5 4"/></svg>${t}</span>`,b0=x.L?.[0]?.[0];h+=`<div class="okl">${lg(GRN,"En iyi hamle")}${x.s&&b0!==undefined&&b0!==x.m?lg(GRY,"Oynanan hamle"):""}${thOk(x)?`${R.th?lg(RED,"Rakibin tehdidi"):""}<button data-q="th" aria-pressed="${!!R.th}">${R.th?"Tehdidi gizle":"Tehdidi göster"}</button>`:""}</div>`;$("note").innerHTML=h;''')
r('dataset.q;if(q==="key"){','dataset.q;if(q==="th"){G.rv.th=!G.rv.th;return draw()}if(q==="key"){')
# --- rovans
r('if(o.want===Q.no&&G.net.want!==Q.no&&$("ewhy")&&!$("ewhy").dataset.w){$("ewhy").dataset.w=1;$("ewhy").append(" Rakibin rövanş istiyor.")}return}','rvLook(o);return}')
r('/* sonuç iki tarafta aynı olmalı:','''function rvLook(o){const n=G.net,e=$("ewhy");if(o.want===Q.no&&n.want!==Q.no&&!n.rj&&!$("rvq")&&e){const d=document.createElement("div");d.id="rvq";d.innerHTML=`<b>${G.why==="iptal"?"Rakibin yeniden oynamak istiyor":"Rakibin rövanş istiyor"}</b><button data-e="rvn">'''+X+'''Ret</button><button data-e="rvy" class="main">'''+OKI+'''Kabul</button>`;e.after(d);tone(523,784,.12,.25,0,"sine");if($("end").hidden)tip("Rakibin rövanş istiyor")}
 if(o.rj===Q.no&&n.want===Q.no&&!n.rd){n.rd=1;const b=$("end").querySelector('[data-e="again"]');if(b){b.disabled=true;b.textContent="Rakibin rövanş istemedi"}}}
/* sonuç iki tarafta aynı olmalı:''')
r('want:Q.want||g?.net.want||0,nick:','want:Q.want||g?.net.want||0,rj:g?.net.rj?Q.no:0,nick:')
r('$("end").onclick=e=>{const k=e.target.dataset.e;','$("end").onclick=e=>{const k=e.target.closest("[data-e]")?.dataset.e;if(k==="rvn"&&G?.net){G.net.rj=1;$("rvq")?.remove();return pub()}if(k==="rvy"&&G?.net){G.net.want=G.net.no;$("rvq").innerHTML="<b>Yeni maç başlıyor</b>";pub();return sync()}')
r('if(k==="again"){G.net.want=G.net.no;','if(k==="again"){$("rvq")?.remove();G.net.rj=0;G.net.want=G.net.no;')
# --- geri alma satiri, onceki / sonraki
r('<span>Geri</span></button><button data-n="+"','<span>Önceki</span></button><button data-n="+"');r('<span>İleri</span></button></div><div id="ctl">','<span>Sonraki</span></button></div><div id="ctl">')
r('<div id="side"><div id="mvl"></div>','<div id="side"><div id="ubr" hidden><button id="ubt"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.500 12a7.500 7.500 0 1 0 2.400-5.500M4.500 3.500v4.500H9"/></svg>Hamlemi geri al</button></div><div id="mvl"></div>')
h,c=re.subn(r'<button data-k="undo">.*?</button>','',h,count=1);assert c==1
r('$("mor").querySelector("[data-k=undo]").disabled=$("undo").classList.contains("off");','')
r('$("more").hidden=!mo;','$("more").hidden=$("ubr").hidden=!mo;$("ubt").disabled=$("undo").classList.contains("off");')
r('$("more").onclick=()=>','$("ubt").onclick=()=>$("undo").click();$("more").onclick=()=>')
# --- on hamle ayari
r('+pick("spd","Hamle animasyonu"','+pick("pmo","Ön hamlede kendi taşının üstüne dokunarak oyna",[[0,"Kapalı"],[1,"Açık"]],+!!U.pmo)+`<p class="note" style="margin:0 0 6px">Örnek: Rakip taşını alırsa geri almak için, sıra sende değilken önce kendi taşına, sonra korumak istediğin taşına dokun. Sürükleyerek her zaman yapabilirsin.</p>`+pick("spd","Hamle animasyonu"')
r('if(sel>=0&&!mine&&preL().includes(sel*64+i))','if(sel>=0&&sel!==i&&(!mine||U.pmo)&&preL().includes(sel*64+i))')
# --- arkadas onayi
r("""U.fr={...U.fr,[id]:{n:n||"",at:Date.now(),al:[]}}""","""U.fr={...U.fr,[id]:{n:n||"",at:Date.now(),al:[],...(REQ.has(id)?{ok:Date.now()}:{})}}""")
r('addFr(v);$("fi").value="";frs();tip("Eklendi. O da seni ekleyince onaylanır")','addFr(v);$("fi").value="";frs();tip("İstek gönderildi, bu kodun sahibi kabul edince arkadaş olursunuz")')
r('tip(addFr(id,nm)?`${nm||"Arkadaşın"} listene eklendi`','tip(addFr(id,nm)?`İstek gönderildi, ${nm||"arkadaşın"} kabul edince arkadaş olursunuz`')
r('seni arkadaş olarak ekledi`)','arkadaşın olmak istiyor, Arkadaşlar\'dan cevapla`)');r('<small>Seni arkadaş olarak ekledi</small>','<small>Arkadaşın olmak istiyor</small>')
h,c=re.subn(r'<button data-fy="\$\{q\.id\}" class="main">Kabul et</button><button data-fn="\$\{q\.id\}" class="ic" aria-label="İsteği sil"><svg.*?</svg></button>','<button data-fy="${q.id}" class="main">Kabul</button><button data-fn="${q.id}">Ret</button>',h);assert c==1
r('const L=FR().map(([i,f])=>[i,f,frPeer(i,f)]).sort((a,b)=>','const pd=(i,f)=>!f.ok&&!vsG(i,f).length,L=FR().map(([i,f])=>[i,f,frPeer(i,f)]).sort((a,b)=>pd(a[0],a[1])-pd(b[0],b[1])||')
r('<small>${t}${w+l+d?`, sen ${w} o ${l}`:""}${!f.ok&&!p?", henüz onaylamadı":""}</small></span></button><button data-fc="${i}">Meydan oku</button></div>','<small>${pd(i,f)?"Kabul etmesi bekleniyor":`${t}${w+l+d?`, sen ${w} o ${l}`:""}`}</small></span></button>${pd(i,f)?"":`<button data-fc="${i}">Meydan oku</button>`}</div>')
r('$("frd").dataset.i=i;','$("frd").dataset.i=i;$("frg").hidden=!f.ok&&!L.length;if($("frg").hidden){$("frs2").textContent="Kabul etmesi bekleniyor"}')
r('addFr(G.net.fid,G.net.opp);e.target.disabled=true;e.target.textContent="Eklendi"','const kb=REQ.has(G.net.fid);addFr(G.net.fid,G.net.opp);e.target.disabled=true;e.target.textContent=kb?"Eklendi":"İstek gönderildi"')
# --- hesap: sureye gore puan cift listesi olarak saklaniyordu, okunurken dusuyordu
r('num=o=>Object.fromEntries(Object.entries(o&&typeof o==="object"?o:{}).filter(','num=o=>Object.fromEntries((Array.isArray(o)?o.filter(z=>Array.isArray(z)):Object.entries(o&&typeof o==="object"?o:{})).filter(')
# --- balon pencerelerin onunde
r('function tip(t){const e=$("tip");e.textContent=t;e.hidden=false;clearTimeout(tipT);tipT=setTimeout(()=>e.hidden=true,2600)}','function tip(t,big){const e=$("tip");e.textContent=t;e.classList.toggle("big",!!big);e.hidden=false;try{if(e.showPopover){e.popover="manual";if(e.matches(":popover-open"))e.hidePopover();e.showPopover()}}catch{}clearTimeout(tipT);tipT=setTimeout(()=>{e.hidden=true;try{e.hidePopover?.()}catch{}},big?3000:t.length>44?4200:2600)}')
# --- pencere kapaninca alttaki dugmeye sizan dokunus
r('function show(id){clean();','function show(id){clean();if($(id).hidden)swT=Date.now();')
r('const SEC=["home"','''let swT=0;const DS=[];{const P=HTMLDialogElement.prototype,f=P.showModal;P.showModal=function(){f.call(this);const i=DS.indexOf(this);if(i>=0)DS.splice(i,1);DS.push(this)};const c=P.close;P.close=function(v){if(this.open)swT=Date.now();return c.call(this,v)}}
document.addEventListener("close",e=>{const i=DS.indexOf(e.target);if(i>=0){DS.splice(i,1);swT=Date.now()}},true);
addEventListener("click",e=>{if(e.isTrusted&&e.detail&&Date.now()-swT<380&&!e.target.closest("#board,#pad,#tabs,.hand")){e.stopPropagation();e.preventDefault()}},true);
const SEC=["home"''')
# --- geri
r('$("back").onclick=leave;','''/* canlı maçtan çıkarken sorulur; pes sayılmaz */
function leaveQ(){const g=ng();if(!g||g.over)return leave();$("bkt").textContent=g.hist.length<2?"1 dakika içinde dönmezsen maç iptal olur.":"Pes etmiş sayılmazsın ama saatin işler. 1 dakika içinde dönmezsen maçı kaybedersin.";$("bkd").showModal()}
$("bky").onclick=()=>$("bkd").close();$("bkn").onclick=()=>{$("bkd").close();leave()};$("back").onclick=leaveQ;''')
r('<dialog id="chd">','<dialog id="bkd"><h2 style="font-size:24px;margin:0">Maçtan çıkılsın mı?</h2><p id="bkt"></p><button id="bky" class="main">Maçta kal</button><button id="bkn">Menüye dön</button></dialog><dialog id="chd">')
i=h.index('window.zeminBack=()=>');j=h.index('\n',h.index('if(WEB&&!window.ZeminApp){let hs=false',i))
h=h[:i]+'''let exT=0;window.zeminBack=()=>{const d=DS.filter(x=>x.open).at(-1);if(d){if(d.id==="rvd")rStop();else d.close();return true}if(!$("mor").hidden||!$("ast").hidden){$("mor").hidden=true;astOff();return true}
 if($("home").hidden){if(TABS.some(t=>!$(t).hidden)){show("home");return true}if($("game").hidden)document.querySelector("section:not([hidden]) [data-home]")?.click();else leaveQ();return true}
 if(Date.now()-exT<3000)return false;exT=Date.now();tip("Çıkmak için tekrar geri bas",1);return true};
if(WEB&&!window.ZeminApp){let hs=false;const arm=()=>{if(!hs&&Date.now()-exT>=3000){hs=true;history.pushState({z:1},"")}};addEventListener("click",arm,true);addEventListener("popstate",()=>{if(!hs||location.hash)return;hs=false;zeminBack();if(Date.now()-exT<3000)setTimeout(arm,3050);else arm()})}'''+h[j:]
# --- ders sonu
r('function lessonMove(m,o){','const endSee=()=>setTimeout(()=>{const r=$("end").getBoundingClientRect();if(r.bottom>innerHeight-8)scrollTo({top:scrollY+r.bottom-innerHeight+14,behavior:calm?"auto":"smooth"})},450);function lessonMove(m,o){')
r('Object.assign(U,m.U);pastSave()','Object.assign(U,m.U);pastSave()')
r('${z?"İlk maçına başla":"Devam"}</button></div>`}','${z?"İlk maçına başla":"Devam"}</button></div>`;$("say").hidden=true;endSee()}')
open('page.html','w').write(h)
