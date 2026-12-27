import json,os
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,b)
P=json.load(open('poster2.json')) if os.path.exists('poster2.json') else {'v':'0','ar':{},'l':{'0':{},'1':{}}}
# ---- acilis: hazir keskin resimler, 3B arka planda hazirlanir
r('artOne=e=>{if(z3W','''SA=%s,SV0="%s",SIM=new Map,SN=/^(net|ai|two|ed|chest|pz|sw|sb|bot|lig\\d)$/;
/* hazır resim: yalnızca klasik takımda; açılışta hiçbir şey hesaplanmaz */
function sttc(e){const n=e.dataset.art,f=e.classList.contains("full"),w=e.clientWidth,h=e.clientHeight;if(!WEB||!w||!SN.test(n)||(U.sb||"b0")!=="b0"||(U.sp||"p0")!=="p0"||f&&!(Math.abs(w/h/SA[n]-1)<.3)||!f&&SA[n])return false;const k=(U.ch?1:0)+"-"+n;let i=SIM.get(k);if(!i){i=new Image;i.decoding="async";i.src=`a${k}.webp?v=${SV0}`;SIM.set(k,i)}if(i.bad)return false;
 const d=()=>{const c=cvs(e,w,h),W=f?Math.max(w,h*i.width/i.height):Math.min(w,h*1.613),H=W*i.height/i.width;c.imageSmoothingQuality="high";c.drawImage(i,(w-W)/2,(h-H)/2,W,H)};if(i.complete&&i.width)d();else{i.addEventListener("load",()=>e.isConnected&&e.dataset.art===n&&d(),{once:true});i.addEventListener("error",()=>{i.bad=1;if(e.isConnected)artOne(e)},{once:true})}return true}
const artOne=e=>{if(sttc(e))return;if(z3W'''%(json.dumps(P['ar']),P['v']))
i=h.index('SA={');j=h.rindex('artOne(e)},',0,i);h=h[:j]+'artOne(e)};const '+h[j+len('artOne(e)},'):]
i=h.index('window.z3Ready=()=>{');j=h.index('\n',i)
h=h[:i]+'''window.z3Hero=()=>{document.body.classList.remove("pst");if(!$("home").hidden){heroStart();lgT=0;logoRun()}};
window.z3Ready=()=>{z3W=false;document.body.classList.remove("z3w");const t=TABS.find(t=>!$(t).hidden);if(!t)return;if(t==="home"){cancelAnimationFrame(HERO.raf);heroStart()}const L=[...$(t).querySelectorAll("canvas[data-art]")].filter(e=>e.dataset.art!=="coin");(function f(){const e=L.shift();if(!e)return;if(e.isConnected)artOne(e);setTimeout(f,30)})();dayArt($(t));if($("lgd").open)road()};'''+h[j:]
r('function logoRun(){if(lgT||calm||z3W)return;','function logoRun(){if(lgT||calm||z3W||window.Z3?.live())return;')
r('document.body.classList.toggle("pst",z3W);','document.body.classList.toggle("pst",z3W&&(()=>{try{const u=JSON.parse(localStorage.getItem("zemin-1"));return(u.sb||"b0")==="b0"&&(u.sp||"p0")==="p0"}catch{return true}})());')
css=''
for v,s in(('0','.pst'),('1','.pst.pch')):
    for k,u in P['l'][v].items():css+=f'{s} #logo span:nth-child({k[1:]}){{background-image:url({u})}}'
    css+=f'{s} #hero::before{{background-image:url(a{v}-hero.webp?v={P["v"]})}}@media(min-height:710px){{{s} #hero::before{{background-image:url(a{v}-herot.webp?v={P["v"]})}}}}'
r('<!--WEBHEAD-->','<!--WEBHEAD--><script>try{const c=+!!(JSON.parse(localStorage.getItem("zemin-1"))||{}).ch;for(const n of[innerHeight>=710?"herot":"hero","net","ai"])new Image().src=`a${c}-${n}.webp?v=%s`}catch{}</script>'%P['v'])
# ---- her sure icin ayri puan
r('const auto=()=>{let b=0;ELO.forEach((e,i)=>{if(Math.abs(e-U.r)<Math.abs(ELO[b]-U.r))b=i});return b};','const rOf=k=>U.rs?.[k]??U.r,gOf=k=>U.gs?.[k]??0,tcN=k=>k==="0"?"Süresiz":k,lastTc=()=>TC[U.lt]!==undefined?U.lt:"5+3",auto=()=>{const r=rOf(U.cfg.tc);let b=0;ELO.forEach((e,i)=>{if(Math.abs(e-r)<Math.abs(ELO[b]-r))b=i});return b};')
r('const ex=1/(1+10**((ELO[G.lv]-U.r)/400)),d=Math.round((U.g<12?56:28)*(sc-ex));U.r=Math.max(100,U.r+d);U.g++;','const k=G.tc?.k||"0",r1=rOf(k),ex=1/(1+10**((ELO[G.lv]-r1)/400)),d=Math.max(100,r1+Math.round((gOf(k)<12?56:28)*(sc-ex)))-r1;U.rs={...U.rs,[k]:r1+d};U.gs={...U.gs,[k]:gOf(k)+1};U.lt=k;U.g++;')
r('G.rated?`${U.r} puan$','G.rated?`${rOf(G.tc?.k||"0")} puan$')
r('d:G.rated?U.r-r0:0,r:U.r,','d:G.rated?G.dr||0:0,r:rOf(G.tc?.k||"0"),rk:1,')
r('U.les?`Puanın ${U.r}`:"Yedi seviye"','U.les?`${tcN(lastTc())} puanın ${rOf(lastTc())}`:"Yedi seviye"')
r('[[U.r,"puanın"]','[[rOf(lastTc()),`${tcN(lastTc())} puanı`]')
r('$("menick").value=U.nick;$("mst")','$("menick").value=U.nick;$("rts").innerHTML=Object.keys(TC).map(k=>`<span class="${gOf(k)?"":"no"}"><b>${gOf(k)?rOf(k):"–"}</b>${tcN(k)}</span>`).join("");$("mst")')
r('<div id="mst"></div>','<div id="mst"></div><h3 class="rth">Süreye göre puanın</h3><div id="rts"></div>')
r('Number.isFinite(p.r)?p.r:U.r;return w>40||Math.abs(o-U.r)','Number.isFinite(p.r)?p.r:rOf(qt);return w>40||Math.abs(o-rOf(qt))')
r('t:qt,r:U.r}','t:qt,r:rOf(qt)}');r('Math.abs((p.presence.r??U.r)-U.r)','Math.abs((p.presence.r??rOf(qt))-rOf(qt))')
r('const UK=["r",','const UK=["rs","gs","r",')
r('(k=>[k,x.U[k]??0])','(k=>[k,k==="rs"||k==="gs"?Object.entries(x.U[k]||{}).sort():x.U[k]??0])')
r('u={r:n(x,"r")','num=o=>Object.fromEntries(Object.entries(o&&typeof o==="object"?o:{}).filter(([k,v])=>TC[k]!==undefined&&Number.isFinite(v)).sort()),RS={...num(y.U.rs),...num(x.U.rs)},GS={...num(y.U.gs),...num(x.U.gs)},XR=num(x.U.rs),u={r:n(x,"r")')
r('{u.r+=+m.d||0;u.g++;','{if(!m.rk)u.r+=+m.d||0;else if(XR[m.tc]!==undefined){RS[m.tc]=Math.max(100,RS[m.tc]+(+m.d||0));GS[m.tc]=(GS[m.tc]||0)+1}u.g++;')
r('U:{...u,day:','U:{...u,rs:num(RS),gs:num(GS),day:')
r('/^[bp]\\d$/.test(k)','/^[bpk]\\d$/.test(k)')
r('dc:0,own:[],sb:"",sp:""}','dc:0,own:[],sb:"",sp:"",rs:{},gs:{},lt:"",ik:""}')
# gecmis grafigi: secilen sure
r('let rr=U.r;const V=[U.r];for(const m of PAST)if(m.rated){rr-=','const HK=[...Object.keys(TC).filter(k=>gOf(k)),...(PAST.some(m=>m.rated&&!m.rk)?["x"]:[])];if(!HK.includes(HC))HC=HK.includes(lastTc())?lastTc():HK[0];const R0=HC==="x"||HC===undefined?U.r:rOf(HC);let rr=R0;const V=[R0];for(const m of PAST)if(m.rated&&(HC==="x"||HC===undefined?!m.rk:m.rk&&m.tc===HC)){rr-=')
r('if(V.length>2){const a=Math.min(...V)-12','const hch=HK.length>1?`<div class="hch">${HK.map(k=>`<button data-hc="${k}" aria-pressed="${k===HC}">${k==="x"?"Eski genel":tcN(k)}</button>`).join("")}</div>`:"";if(HK.length&&V.length<2)g=`<div class="hg">${hch}</div>`;if(V.length>1){const a=Math.min(...V)-12')
r('g=`<div class="hg"><div><b>${U.r}</b><small>puan</small>','g=`<div class="hg">${hch}<div><b>${R0}</b><small>${HC==="x"||!HC?"puan":`${tcN(HC)} puanın`}</small>')
r('let thO=null;function openPast(){','let HC,thO=null;function openPast(){')
r('if(e.target.closest("[data-go]"))return openNew("ai");','if(e.target.closest("[data-go]"))return openNew("ai");const hc=e.target.closest("[data-hc]");if(hc){HC=hc.dataset.hc;const y=scrollY;openPast();return scrollTo(0,y)}')
# ---- online: ad yalnizca profilde
r('<label id="nk">Adın<input id="nick" maxlength="14" autocomplete="off" placeholder="Rakibinin göreceği ad"></label>','')
r('$("nick").value=U.nick;','')
r('if(!$("new").hidden&&$("new").classList.contains("net")){const v=$("nick").value.trim();if(v!==U.nick){U.nick=v;U.nt=Date.now();accPush()}}','')
r('Online maçlar puanını değiştirmez. Takma ad kullan, gerçek bilgilerini yazma.','Online maçlar puanını değiştirmez.')
# ---- bekleme ekrani
i=h.index('<p id="ltxt"></p>');j=h.index('<button id="lshare"',i)
h=h[:i]+'<div id="lst"><i></i><i></i><i></i><svg class="b" data-mini="b-1" aria-hidden="true"></svg></div><b id="lclk" role="timer">0:00</b><div id="lchp"></div><div id="lcode"></div><p id="ltxt"></p>'+h[j:]
r('function lobby(t,x,c,bg){','let lbT=0,lb0=0;function lobTick(){clearInterval(lbT);const f=()=>{if($("lobby").hidden)return clearInterval(lbT);const s=(Date.now()-lb0)/1e3|0;$("lclk").textContent=`${s/60|0}:${String(s%60).padStart(2,"0")}`;if(LB){const w=Math.round(120+s*12);$("lchp").innerHTML=[`${qtc()} süre`,+U.cfg.qs?`${U.cfg.qs}×${U.cfg.qs} tahta`:"Tahta fark etmez",s>40?"Bütün puanlar":`${Math.max(100,rOf(qtc())-w)} ile ${rOf(qtc())+w} puan`].map(x=>`<span>${x}</span>`).join("")}else $("lchp").innerHTML=""};f();lbT=setInterval(f,1000)}\nfunction lobby(t,x,c,bg){if(!bg||!lb0)lb0=Date.now();const q=t==="Rakip aranıyor";$("lobby").classList.toggle("srch",q);$("lcode").hidden=!c;$("lend").textContent=q?"Aramayı bırak":c?"Masayı kapat":"Vazgeç";')
r('if(bg)waitLook();else show("lobby")}','if(bg)waitLook();else{show("lobby");minis($("lobby"));lobTick()}}')
r('`${qtc()}, önce puanı sana yakın olanlar. Beklerken başka ekranlara geçebilirsin, rakip gelince haber veririm.`','"Puanı sana en yakın rakip aranıyor. Bu arada gezebilirsin, bulununca haber veririm."')
r('if(waiting())show("lobby")','if(waiting()){show("lobby");minis($("lobby"));lobTick()}')
# ---- ayarlar: ana ekranda, profil dugmesi, ikon secimi
r('<button class="jet"></button></div><div id="ht">','<button class="jet"></button><button data-set class="hset" aria-label="Ayarlar"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h9M19 7h1M4 17h1M11 17h9" fill="none" stroke="currentColor" stroke-width="2.300" stroke-linecap="round"/><circle cx="16" cy="7" r="2.700" fill="none" stroke="currentColor" stroke-width="2.300"/><circle cx="8" cy="17" r="2.700" fill="none" stroke="currentColor" stroke-width="2.300"/></svg></button></div><div id="ht">')
r('</svg></button></div>`+pick("snd"','</svg></button></div>${$("game").hidden?`<button class="pfb" data-pf>Profil ayarları<svg class="chv" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>`:""}${WEB?ikons():""}`+pick("snd"')
r('$("sets").onclick=e=>{','''let IV="";const ikU=k=>k==="k0"||!k?"icon-192.png":`icon-${k}.png`,ikC=()=>SETS[U.ik]&&owned().includes(U.ik)?U.ik:"k0",ikNo=()=>window.ZeminApp&&!ZeminApp.setIcon;
function ikons(){const c=ikC(),O=owned();return`<fieldset><legend>Uygulama ikonu</legend><div class="iks">${Object.entries(SETS).filter(([,s])=>s[1]==="k").map(([k,s])=>`<button type="button" data-ik="${k}" class="${k===c?"cur":""}" aria-label="${s[0]}${k===c?", kullanılıyor":O.includes(k)?"":`, ${s[2]} jeton`}"><img src="${ikU(k)}" alt=""><small>${k===c?"Seçili":O.includes(k)?s[0]:IV===k?"Tekrar bas":`${jtk}${s[2]}`}</small></button>`).join("")}</div></fieldset>`}
function ikon(){if(!WEB)return;for(const l of document.querySelectorAll('link[rel="icon"],link[rel="apple-touch-icon"]'))l.href=ikU(ikC())}
function ikSet(k){if(ikNo())return tip("Önce uygulamanın yeni sürümünü kur");if(!owned().includes(k)){const p=SETS[k][2];if(jeton()<p)return tip(`${p-jeton()} jeton daha gerekiyor`);if(IV!==k){IV=k;return sets()}U.own=[...(U.own||[]),k].sort();tone(660,1320,.1,.35,0,"sine")}IV="";U.ik=k;save();accPush();ikon();coins();sets();try{window.ZeminApp?.setIcon?.(+k[1])}catch{}tip(window.ZeminApp?"İkon birkaç saniyede değişir":"İkon değişti")}
$("sets").onclick=e=>{if(e.target.closest("[data-pf]")){$("dlg").close();return show("me")}const ib=e.target.closest("[data-ik]");if(ib)return ikSet(ib.dataset.ik);''')
r('b.onclick=()=>{sets();$("dlg").showModal()}','b.onclick=()=>{IV="";sets();$("dlg").showModal();arts($("sets"))}')
r('function sets(){$("sets").innerHTML=','function sets(){queueMicrotask(()=>{if($("dlg").open)arts($("sets"))});$("sets").innerHTML=')
r('["#6b2233","#9a4055","#3a0d18","#ffe9e2"]]]}','["#6b2233","#9a4055","#3a0d18","#ffe9e2"]]],\n k0:["Klasik","k",0],k1:["Siyah şah","k",150],k2:["Altın taç","k",250],k3:["Üç boyutlu","k",400]}')
# deneme hesabi: her sey acik
r('owned=()=>["b0","p0",...(U.own||[]).filter(k=>SETS[k])],jeton=()=>','vip=()=>{try{return!!ACC&&plain(ACC.n)==="eee"}catch{return false}},owned=()=>vip()?Object.keys(SETS):["b0","p0","k0",...(U.own||[]).filter(k=>SETS[k])],jeton=()=>vip()?9999:')
r('accLook();$("site").hidden=WEB;','accLook();ikon();$("site").hidden=WEB;')
css+='''
#new{animation-name:inf}@keyframes inf{from{opacity:0}}
#wait{position:relative;z-index:3;margin-bottom:22px;border-radius:24px;padding:10px 8px 10px 18px;box-shadow:0 1px 0 #ffffff33 inset,0 8px 16px #0007}#wait #wgo{border-radius:18px;box-shadow:none}
#tb .hset{width:40px;height:40px;min-height:40px;padding:0;border-radius:50%;flex:none;display:grid;place-items:center;background:#0c0e13b8;border:1px solid #ffffff22}#tb .hset svg{width:21px;height:21px}#tb .jet{margin-left:0}@media(max-width:430px){#tb #live span+span{display:none}#get{width:40px;min-height:40px!important;padding:0!important;justify-content:center}}
.pfb{display:flex;align-items:center;justify-content:space-between;min-height:52px;padding:6px 14px 6px 18px;border-radius:18px;font-weight:700;font-size:16px;background:linear-gradient(110deg,#2b6078,#1d3442)}.pfb .chv{width:19px;height:19px;fill:none;stroke:currentColor;stroke-width:2.300}
.iks{display:grid;grid-template-columns:repeat(4,1fr);gap:9px}.iks button{display:grid;justify-items:center;gap:6px;padding:0;background:none;border:0;min-height:0}.iks img{width:100%;aspect-ratio:1;border-radius:24%;box-shadow:0 5px 10px #0008}.iks .cur img{outline:3px solid #f0b93a;outline-offset:2px}.iks small{display:flex;align-items:center;gap:4px;font-size:12.5px;font-weight:600;color:#dbe2e5;white-space:nowrap}.iks .cur small{color:#ffd36b}
.rth{margin:14px 2px 8px;font-size:15px;color:#b3c1c8}#rts{display:grid;grid-template-columns:repeat(3,1fr);gap:7px}#rts span{border-radius:16px;padding:10px 4px;text-align:center;font-size:13px;color:#bfcbd1;background:linear-gradient(#26333d,#1b2129);box-shadow:0 1px 0 #ffffff1f inset}#rts b{display:block;font:800 20px/1.15 Archivo,sans-serif;color:#fff}#rts .no{opacity:.55}
.hg .hch{display:flex;gap:6px;overflow-x:auto;padding:0 8px 12px}.hch button{flex:none;min-height:34px;padding:4px 13px;border-radius:17px;font-size:14px;font-weight:650;background:#ffffff14}.hch button[aria-pressed=true]{background:#f0b93a;color:#2a1b02}
#lobby:not(.srch) #lst{width:138px;margin:34px 0 22px}#lobby:not(.srch) #lchp{display:none}
#lobby{gap:14px;justify-items:center;min-height:calc(100svh - 40px);align-content:start;grid-template-columns:minmax(0,1fr)}#lobby .head{justify-self:stretch}#lobby>button{justify-self:stretch;border-radius:22px;min-height:54px;font-size:17px;font-weight:700}#lobby>button:not(.main){background:linear-gradient(#475464,#313b47)}#lst{position:relative;width:min(52vw,210px);aspect-ratio:1;margin:46px 0 34px;display:grid;place-items:center}#lst .b{width:100%;aspect-ratio:1;border-radius:14px;box-shadow:0 0 0 6px #14171d,0 0 0 8px #ffffff24,0 22px 34px #000b;position:relative;animation:lflo 3.6s ease-in-out infinite}@keyframes lflo{50%{transform:translateY(-7px)}}#lst i{position:absolute;inset:-4%;border-radius:26%;border:3px solid #f0b93a;opacity:0;animation:lrg 3.3s cubic-bezier(.2,.6,.4,1) infinite}#lst i:nth-child(2){animation-delay:1.1s;border-color:#5d93ab}#lst i:nth-child(3){animation-delay:2.2s;border-color:#b0647a}@keyframes lrg{0%{transform:scale(.92);opacity:.75}100%{transform:scale(1.62);opacity:0}}#lclk{font:800 34px/1 Archivo,sans-serif;font-variant-numeric:tabular-nums}#lchp{display:flex;flex-wrap:wrap;justify-content:center;gap:7px;min-height:34px}#lchp span{padding:7px 13px;border-radius:17px;background:#0c0e1385;font-size:14.5px;font-weight:600;color:#dbe4e8}#lobby{border-radius:0}#lobby #ltxt{color:#b9c6cc;max-width:330px;font-size:15.5px;margin-bottom:10px}#lcode{justify-self:stretch;border-radius:24px!important;background:#0c0e1385!important}#lcode[hidden]{display:none}body:has(#lobby:not([hidden])){background:radial-gradient(120vw 60svh at 50% 32svh,#285a70 0,#1d3a4a 42%,#14171d 100%) fixed #14171d}@media(prefers-reduced-motion:reduce){#lst .b,#lst i{animation:none}}
'''
r('</style>\n<nav id="tabs"',css+'</style>\n<nav id="tabs"')
open('page.html','w').write(h)
