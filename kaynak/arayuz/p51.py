# başlangıç puanı, ilk 5 maçta hızlı puan ve isabet, sıralama yazısı, satın alma penceresi, yumuşak pencereler, engelleme
import re
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:110]);h=h.replace(a,b)
r('${K?"Şahın hamlelerini göster":"Buradan oyna"}','${K?"Şahın hamlelerini göster":"Buradan oyna (bot ile)"}')
# --- ceza kaydı ile satın alma kaydı aynı ada yazıyordu
r('const p=U.pn?.d===day()?{...U.pn}:{d:day(),n:0,k:0,w:0};U.pn=p;','const p=U.pq?.d===day()?{...U.pq}:{d:day(),n:0,k:0,w:0};U.pq=p;')
r('const w=(U.pn?.w||0)-Date.now()','const w=(U.pq?.w||0)-Date.now()')
r('nzR=U=>{','nzR=U=>{if(U.pn&&!Array.isArray(U.pn)){U.pq=U.pn;U.pn=[]}')
# --- online puan
r('const OL=[["Toprak",0,"#8a6244"],["Taş",560,"#7b858e"],["Bronz",660,"#b0713a"],["Gümüş",780,"#9fb0bb"],["Altın",920,"#d49e2c"],["Elmas",1080,"#4fa6c0"]],orN=()=>U.og?U.or:500,',
'''const OL=[["Toprak",0,"#8a6244"],["Taş",400,"#7b858e"],["Bronz",650,"#b0713a"],["Gümüş",900,"#9fb0bb"],["Altın",1200,"#d49e2c"],["Elmas",1500,"#4fa6c0"]],PLC=5,orN=()=>U.og?U.or:U.ob??200,otN=()=>(U.og||0)<PLC?0:tierOf(U.or,U.ot||0),''')
i=h.index('const eloD=(sc,o)=>');j=h.index('/* maçtan jeton:',i)
h=h[:i]+'''/* ilk 5 puanlı maçta puan hızlı oturur ve hamle isabeti de sayılır; sonra yalnız sonuç ve iki tarafın puanı. İki taraf da çok maç yapmışsa değişim küçülür */
const eloD=(sc,o,oc,a)=>{const p=orN(),g=U.og||0,x=sc-1/(1+10**((o-p)/400));let d;if(g<PLC){const m=Number.isFinite(a)?.5+.9*Math.max(0,Math.min(1,(a-45)/45)):1;d=Math.max(-150,Math.min(150,160*x*(sc===1?m:sc===0?1.9-m:1)));if(sc===1)d=Math.max(5,d)}else d=x*(Number.isFinite(oc)&&oc<PLC?13:g<30?26:Number.isFinite(oc)&&oc<30?20:16);return Math.max(100,p+Math.round(d))-p};
function onAdd(d,w){U.or=orN()+d;U.og=(U.og||0)+1;U.ow=(U.ow||0)+(w?1:0);U.ot=U.og<PLC?0:tierOf(U.or,U.ot||0)}
function onTxt(t0){const d=G.od,g=U.og;return` Online puanın ${U.or}${G.pl&&d<0?", henüz oturuyor":` (${d<0?"−":"+"}${Math.abs(d)})`}.${G.pl?g===PLC?` ${OL[U.ot][0]} ligine yerleştin!`:"":U.ot>t0?` ${OL[U.ot][0]} ligine çıktın!`:U.ot<t0?` ${OL[U.ot][0]} ligine indin.`:""}`}
function onRate(w){const n=G.net,t0=otN();if(!n.cfg?.rt)return" Puansız maç.";if(G.hist.length<2||!n.fid)return"";if(sameN(n.fid)>=3)return" Bugün bu kişiyle 3 puanlı maç doldu, bu maç puansız.";G.pl=(U.og||0)<PLC;const d=eloD(w<0?.5:w===G.me?1:0,n.oor||500,n.oc);onAdd(d,w===G.me);G.od=d;beatNow();if(G.pl){for(const h of G.hist)if(!h.L)rQ.push({h,ms:140,done:rAuto});rOn=Math.max(rOn,1);setTimeout(rPump,2400)}return`<span id="ort">${onTxt(t0)}</span>`}
/* ilk 5 maçta hamleler değerlendirilince puan isabete göre bir kez düzeltilir */
function onAcc(){if(G?.mode!=="net"||G.arch||!G.pl||G.od===undefined||G.aD!==undefined)return;const a=+acc(G.me);if(!Number.isFinite(a))return;G.aD=a;const w=G.win,m=PAST.find(x=>x.id===G.id);U.or-=G.od;U.og--;if(w===G.me)U.ow--;const d=eloD(w<0?.5:w===G.me?1:0,G.net.oor||500,G.net.oc,a);onAdd(d,w===G.me);G.od=d;if(m){m.od=d;pastSave()}save();accPush();beatNow();if($("ort"))$("ort").textContent=onTxt(0);if(!inRv()&&!(G.fxT>Date.now())&&!mtS)draw()}
/* başlangıç sorusu: online'a ilk girişte bir kez, atlanabilir */
const obN=()=>WEB&&!U.og&&U.ob===undefined;let obF=null;function obQ(f){obF=f||null;if(!$("orq").open)$("orq").showModal()}
$("orq").onclick=e=>{const b=e.target.closest("[data-o]");if(b){U.ob=+b.dataset.o;$("orq").close()}};
$("orq").addEventListener("close",()=>{U.ob??=200;save();accPush();beatNow();const f=obF;obF=null;f?.()});
/* onay penceresi */
let cfF=null;function cfm(o){cfF=o.f;$("cfd").classList.toggle("buy",!!o.jet);$("cfh").textContent=o.t;$("cfj").hidden=!o.jet;if(o.jet)$("cfj").innerHTML=`${jtk}<b>${jeton()}</b>`;$("cfi").innerHTML=o.img||"";$("cfi").hidden=!o.img;$("cft").textContent=o.s||"";$("cft").hidden=!o.s;$("cfy").innerHTML=`<b>${o.ok}</b>${o.sub?`<small>${o.sub}</small>`:""}`;$("cfy").disabled=!!o.off;$("cfd").showModal();arts($("cfd"))}
$("cfn").onclick=()=>$("cfd").close();$("cfy").onclick=()=>{const f=cfF;cfF=null;$("cfd").close();f?.()};$("cfd").onclick=e=>{if(e.target===$("cfd"))$("cfd").close()};
function buyQ(k,f){const s=SETS[k],e=s[2]-jeton();cfm({t:s[0],jet:1,img:s[1]==="k"?`<img src="${ikU(k)}" alt="">`:setSvg(k),ok:e>0?`${e} jeton eksik`:"Al",sub:e>0?"":`${jtk}${s[2]} jeton`,off:e>0,f:()=>{if(owned().includes(k)||jeton()<s[2])return;U.own=[...(U.own||[]),k].sort();U.pn=[...new Set([...(U.pn||[]),k])].sort();tone(660,1320,.1,.35,0,"sine");f()}})}
/* engelleme: bu cihazda ve hesapta durur, karşı tarafa söylenmez */
const isBl=i=>!!U.bl?.[i]&&!U.bl[i].no,blP=p=>pIds(p).some(isBl),blN=()=>isBl(ng()?.net.fid),BL=()=>Object.entries(U.bl||{}).filter(([,b])=>b&&!b.no);
function blAsk(id,n,f){if(!FID.test(id||""))return tip("Rakibin bilgisi henüz gelmedi");cfm({t:`${n||"Bu oyuncu"} engellensin mi?`,s:"Sana yazamaz, seni maça çağıramaz ve rastgele eşleşmezsiniz. Ona haber verilmez. Ayarlardan geri alabilirsin.",ok:"Engelle",f:()=>{U.bl={...U.bl,[id]:{n:n||"",at:Date.now()}};const e=FR().find(([i,x])=>fIds(i,x).includes(id));if(e)U.fr[e[0]]={...e[1],no:1,ok:0,at:Date.now()};REQ.delete(id);save();accPush();navDot();beatNow();tip(`${n||"Oyuncu"} engellendi`);f?.()}})}
function unBl(id){U.bl={...U.bl,[id]:{...U.bl[id],no:1,at:Date.now()}};save();accPush();tip("Engel kaldırıldı")}
function blList(){$("bll").innerHTML=BL().map(([i,b])=>`<div><span>${esc(b.n||"Oyuncu "+i.slice(0,3))}</span><button data-ub="${i}">Engeli kaldır</button></div>`).join("")||'<p class="note">Kimseyi engellemedin. Maçta sohbetten ya da arkadaş kartından engelleyebilirsin.</p>';if(!$("bld").open)$("bld").showModal()}
$("bll").onclick=e=>{const b=e.target.closest("[data-ub]");if(b){unBl(b.dataset.ub);blList()}};$("blx").onclick=()=>$("bld").close();
'''+h[j:]
r('const d=eloD(w<0?.5:w===G.me?1:0,G.net.oor||500);onAdd(d,w===G.me);G.od=d;if(m)m.od=d}','const d=eloD(w<0?.5:w===G.me?1:0,G.net.oor||500,G.net.oc,G.aD);onAdd(d,w===G.me);G.od=d;if(m)m.od=d}')
r('const d=eloD(0,n.oor||500);','const d=eloD(0,n.oor||500,n.oc);')
r('m.rv=rPack(L.slice(0,n));pastSave();accPush()}}','m.rv=rPack(L.slice(0,n));pastSave();accPush()}onAcc()}')
r('ep:Q.ep||0,or:orN(),','ep:Q.ep||0,or:orN(),oc:U.og||0,')
r('G.net.oor=Math.max(100,Math.min(3000,Math.round(o.or)));','{G.net.oor=Math.max(100,Math.min(3000,Math.round(o.or)));if(Number.isInteger(o.oc))G.net.oc=o.oc}')
r('bdg(t===G.me?U.ot||0:tierOf(G.net.oor||500)):""}','t===G.me?(U.og||0)<PLC?"":bdg(otN()):G.net.oc<PLC?"":bdg(tierOf(G.net.oor||500)):""}')
r('G.over&&t===G.me&&G.od!==undefined?','G.over&&t===G.me&&G.od!==undefined&&!(G.pl&&G.od<0)?')
# profil kartı ve sıralama
r('const p=orN(),t=U.ot||0,nx=OL[t+1],e=$("olg");','const p=orN(),t=otN(),nx=OL[t+1],e=$("olg"),lf=PLC-(U.og||0);if(lf>0){e.style.setProperty("--c","#3f5a6b");e.innerHTML=`<div><small>Online puanın</small><b>${p}</b><i><i style="width:${(PLC-lf)/PLC*100}%"></i></i><small>Ligini görmek için ${lf} maç daha oyna</small></div>`}else{')
r('Henüz puanlı online maçın yok"}</small></div>`}$("mst")','Henüz puanlı online maçın yok"}</small></div>`}}$("mst")')
r('.sort((a,b)=>!!b[2]-!!a[2]||b[1]-a[1]);$("fsir").innerHTML=SR.length>1?`<h3>Arkadaşlar arası sıralama</h3>${SR.map((x,k)=>`<div class="${x[3]?"ben":""}"><em>${x[2]?k+1:"–"}</em>${bdg(tierOf(x[1]))}<span>${esc(x[0])}</span><b>${x[2]?x[1]:"maç yok"}</b></div>`).join("")}`:"";',
 '.sort((a,b)=>(b[2]>=PLC)-(a[2]>=PLC)||b[1]-a[1]),lf=PLC-(U.og||0);$("fsir").innerHTML=SR.length>1?`<h3>Arkadaşlar arası sıralama</h3>${lf>0?`<p class="note">Sıralamanı görmek için ${lf} maç daha oyna</p>`:""}${SR.map((x,k)=>{const y=x[2]>=PLC;return`<div class="${x[3]?"ben":""}"><em>${y?k+1:"–"}</em>${y?bdg(tierOf(x[1])):""}<span>${esc(x[0])}</span><b>${x[2]||x[3]?x[1]:"maç yok"}</b></div>`}).join("")}`:"";')
# soru: online'a girişte, meydan okurken, davet kabul ederken, masa kodunda
r('$("opts").innerHTML="";show("new");form()}','$("opts").innerHTML="";show("new");form();if(opp==="net"&&obN())setTimeout(()=>{if(obN()&&!$("new").hidden&&U.cfg.opp==="net"&&!document.querySelector("dialog[open]"))obQ()},420)}')
r('$("chg").onclick=async()=>{ccIn();if(noNet())return;','$("chg").onclick=async()=>{ccIn();if(noNet())return;if(obN())return obQ(()=>$("chg").onclick());')
r('$("invy").onclick=()=>{$("invd").close();','$("invy").onclick=()=>{$("invd").close();if(obN())return obQ(()=>$("invy").onclick());')
r('async function joinCode(c,quiet,bg){if(!bg&&noNet())return;','async function joinCode(c,quiet,bg){if(!bg&&noNet())return;if(!bg&&!quiet&&obN())return obQ(()=>joinCode(c,quiet,bg));')
# --- hesap
r('"ow","ot","jw","pn"]','"ow","ot","jw","pn","ob","bl"]')
r('O={or:n(op,"og")?n(op,"or"):500,og','OB=Math.max(n(a,"ob"),n(b,"ob"))||undefined,O={or:n(op,"og")?n(op,"or"):OB??200,og')
r('O.ot=O.og?tierOf(O.or,','O.ob=OB;O.ot=O.og>=PLC?tierOf(O.or,')
r('fr:mFr(a.U.fr,b.U.fr),nick','fr:mFr(a.U.fr,b.U.fr),bl:mFr(a.U.bl,b.U.bl),nick')
# --- satın alma
r('if(!owned().includes(k)){if(jeton()<s[2]){tip(`${s[2]-jeton()} jeton daha gerekiyor`);if(SAT)shop("j");return}if(SV!==k){SV=k;return shop()}U.own=[...(U.own||[]),k].sort();U.pn=[...new Set([...(U.pn||[]),k])].sort();tone(660,1320,.1,.35,0,"sine")}SV="";','if(!owned().includes(k))return buyQ(k,()=>$("shb").querySelector(`[data-k="${k}"]`)?.click());')
r('SV===k?"Açmak için tekrar bas":','')
r('if(!owned().includes(k)){const p=SETS[k][2];if(jeton()<p)return tip(`${p-jeton()} jeton daha gerekiyor`);if(IV!==k){IV=k;return sets()}U.own=[...(U.own||[]),k].sort();U.pn=[...new Set([...(U.pn||[]),k])].sort();tone(660,1320,.1,.35,0,"sine")}IV="";','if(!owned().includes(k))return buyQ(k,()=>ikSet(k));')
r('IV===k?"Tekrar bas":','')
# --- engelleme bağlantıları
r('function chIn(a){chRoom();if(!Array.isArray(a)||U.chat===false)return;','function chIn(a){chRoom();if(!Array.isArray(a)||U.chat===false||blN())return;')
r('const chOut=()=>{chRoom();return ','const chOut=()=>{chRoom();return blN()?[]:')
r('function chSend(v){if(!chOn()||U.chat===false)','function chSend(v){if(!chOn()||U.chat===false||blN())')
r('function chLook(){const off=U.chat===false,l=$("chl");l.innerHTML=off?','function chLook(){const bk=blN(),off=U.chat===false||bk,l=$("chl");$("chbl").textContent=bk?"Engeli kaldır":"Engelle";$("choff").hidden=bk;l.innerHTML=bk?\'<p class="note">Bu oyuncuyu engelledin. Mesajları gizleniyor, sana artık ulaşamaz.</p>\':off?')
r('${off?"Sohbeti aç":"Sohbeti sustur"}','${off?"Sohbeti aç":"Sustur"}')
r('<button id="choff"></button></div></dialog>','<button id="chbl">Engelle</button><button id="choff"></button></div></dialog>')
r('$("choff").onclick=()=>{','$("chbl").onclick=()=>{const n=ng()?.net;if(!n)return;if(blN()){unBl(n.fid);return chLook()}blAsk(n.fid,n.opp,()=>{chLook();chBtn();pub()})};$("choff").onclick=()=>{')
r('function rvLook(o){','function rvLook(o){if(blN())return;')
r('&&!asked.has(v.code)&&!mute.has(p.peer)){','&&!asked.has(v.code)&&!mute.has(p.peer)&&!blP(p)){')
r('const fit=p=>(!z','const fit=p=>!blP({presence:p})&&(!z')
r('L.presence({w:1,z,t:qt,r:orN()})','L.presence({w:1,z,t:qt,r:orN(),f:myIds()})')
r('const a=ps.find(p=>p.presence.w&&p.presence.inv?.to===r.id','const a=ps.find(p=>p.presence.w&&!blP(p)&&p.presence.inv?.to===r.id')
r('if(!I.length||I.some(x=>mineI.includes(x)))continue;','if(!I.length||I.some(x=>mineI.includes(x)||isBl(x)))continue;')
r('.filter(q=>!isFr(q.id)&&','.filter(q=>!isFr(q.id)&&!isBl(q.id)&&')
r('const L=[...gp].sort(','const L=gp.filter(p=>!blP(p)).sort(')
r('<button id="frx">Listeden çıkar</button></div></dialog>','<div class="fz"><button id="frx">Listeden çıkar</button><button id="frbl">Engelle</button></div></div></dialog>')
r('$("fppl").onclick=()=>{','$("frbl").onclick=()=>{const i=$("frd").dataset.i;blAsk(i,frName(i,U.fr[i]),()=>{$("frd").close();frs()})};$("fppl").onclick=()=>{')
r("""+'<button class="main" data-x>Tamam</button>'}""","""+`<button type="button" class="blb" data-bl>Engellediklerim${BL().length?` (${BL().length})`:""}<svg class="chv" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>`+'<button class="main" data-x>Tamam</button>'}""")
r('$("sets").onclick=e=>{','$("sets").onclick=e=>{if(e.target.closest("[data-bl]"))return blList();')
r('return{U,on:','return{U,on:')
# --- pencereler
r('<dialog id="invd">','''<dialog id="orq"><h2>Zemin'i daha önce oynadın mı?</h2><p>Online puanın buna göre başlar.</p><button data-o="200"><b>Hiç oynamadım</b><small>200 puan</small></button><button data-o="600"><b>Biraz oynadım</b><small>600 puan</small></button><button data-o="1000"><b>Biliyorum</b><small>1000 puan</small></button><button data-o="200" class="gec">Atla</button></dialog><dialog id="bld"><h2>Engellediklerim</h2><div id="bll"></div><button id="blx" class="main">Tamam</button></dialog><dialog id="invd">''')
r('<dialog id="dlg">','<dialog id="cfd"><div class="ch"><h2 id="cfh"></h2><span id="cfj" hidden></span></div><div id="cfi"></div><p id="cft"></p><div class="cb"><button id="cfn">Vazgeç</button><button id="cfy" class="main"></button></div></dialog><dialog id="dlg">')
r('P.showModal=function(){f.call(this);','P.showModal=function(){f.call(this);this._o=Date.now();')
r('if(e.isTrusted&&e.detail&&Date.now()-swT<380','if(e.isTrusted&&e.detail&&Date.now()-(e.target.closest("dialog")?._o||0)<230){e.stopPropagation();e.preventDefault();return}if(e.isTrusted&&e.detail&&Date.now()-swT<380')
r('dialog[open]{animation:dl .22s cubic-bezier(.2,.8,.2,1)}@keyframes dl{from{transform:translateY(14px);opacity:.4}}','')
r('@keyframes lgd{','@keyframes lgd0{');r('animation:lgd .28s cubic-bezier(.2,.9,.3,1)}','}')
r('else{try{','else{try{',h.count('else{try{'))
r('clearTimeout(tipT);tipT=setTimeout(()=>{e.hidden=true;try{e.hidePopover?.()}catch{}},big?3000:t.length>44?4200:2600)}','if(!calm)e.animate([{opacity:0,translate:"0 12px",scale:.96},{opacity:1,translate:"0 0",scale:1}],{duration:200,easing:"cubic-bezier(.2,.8,.2,1)"});clearTimeout(tipT);const hd=()=>{e.hidden=true;try{e.hidePopover?.()}catch{}};tipT=setTimeout(()=>{if(calm)return hd();e.animate([{opacity:1,translate:"0 0"},{opacity:0,translate:"0 8px"}],{duration:130,easing:"ease-in"});tipT=setTimeout(hd,125)},big?3000:t.length>44?4200:2600)}')
r('#rvq{display:grid;','''#tip{pointer-events:none}
@media(prefers-reduced-motion:no-preference){dialog{opacity:0;translate:0 8px;scale:.97;transition:opacity .13s ease-in,translate .13s ease-in,scale .13s ease-in,overlay .13s allow-discrete,display .13s allow-discrete}dialog::backdrop{opacity:0;transition:opacity .13s,overlay .13s allow-discrete,display .13s allow-discrete}dialog[open]{opacity:1;translate:0 0;scale:1;transition:opacity .2s ease-out,translate .2s cubic-bezier(.2,.8,.2,1),scale .2s cubic-bezier(.2,.8,.2,1),overlay .2s allow-discrete,display .2s allow-discrete}dialog[open]::backdrop{opacity:1;transition:opacity .2s}@starting-style{dialog[open]{opacity:0;translate:0 14px;scale:.95}dialog[open]::backdrop{opacity:0}}#chd,#chd[open]{scale:1}@starting-style{#chd[open]{translate:0 60px;scale:1}}#ast,#mor,#rvq,#nxq,#lbot,#wait,#cbub,#drw,#upd{animation:pop .18s cubic-bezier(.2,.8,.2,1)}}@keyframes pop{from{opacity:0;translate:0 10px;scale:.97}}
dialog:not([open]){pointer-events:none}
#orq,#cfd,#bld{border-radius:30px;padding:20px;background:linear-gradient(#2d3642,#1b2028);border-color:#ffffff1a}#orq h2,#cfd h2,#bld h2{margin:0;font-size:22px;overflow-wrap:anywhere}#orq p,#cfd p{margin:7px 0 14px;font-size:15.5px;line-height:1.42;color:#d9dfe2}#orq button:not(.gec){display:flex;align-items:center;justify-content:space-between;width:100%;min-height:58px;margin-bottom:9px;padding:6px 18px;border:0;border-radius:22px;background:linear-gradient(#475464,#313b47);box-shadow:0 1px 0 #ffffff33 inset,0 3px 6px #0006}#orq b{font-size:17px}#orq small{font-size:14.5px;color:#ffd98a;font-weight:650}#orq .gec{display:block;margin:4px auto -6px;min-height:42px;border:0;background:none;color:#b9c6cc;font-size:15px}
#cfd{width:min(370px,calc(100vw - 40px))}#cfd .ch{display:flex;align-items:center;gap:12px}#cfd h2{flex:1}#cfj{display:flex;align-items:center;gap:6px;padding:5px 12px 5px 7px;border-radius:19px;background:#0008;font-size:15.5px}#cfj .cn,#cfy .cn{width:20px;height:20px}#cfj[hidden],#cfi[hidden],#cft[hidden]{display:none}#cfi{display:grid;place-items:center;margin:16px 0}#cfi svg,#cfi img{width:132px;height:132px;border-radius:20px;box-shadow:0 10px 22px -8px #000c}#cfd .cb{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:4px}#cfd .cb button{min-height:58px;border:0;border-radius:22px;font-weight:750;background:linear-gradient(#475464,#313b47)}#cfd .cb .main{background:linear-gradient(#ffdc86,#e9a828);color:#2a1b02;display:grid;place-content:center;justify-items:center;line-height:1.2}#cfy b{font-size:17px}#cfy small{display:flex;align-items:center;gap:4px;font-size:14.5px;font-weight:700}#cfd .cb .main:disabled{background:#39424d;color:#aab4ba;opacity:1}#cfd .cb .main:disabled b{font-size:15px}
#bll{margin:12px 0}#bll div{display:flex;align-items:center;gap:10px;padding:8px 8px 8px 16px;margin-bottom:7px;border-radius:19px;background:#0c0e1366}#bll span{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;font-weight:650}#bll button{min-height:40px;border:0;border-radius:17px;padding:4px 13px;font-size:14.5px;background:linear-gradient(#475464,#313b47)}#blx{width:100%;min-height:50px;border-radius:22px}
.fz{display:flex;justify-content:center;gap:22px}.fz button{display:block;margin:9px 0 0!important;width:auto!important;min-height:42px;border:0;background:none!important;color:#f0a596;font-size:14.5px}#chb{flex-wrap:wrap;justify-content:flex-end}#chb p{flex:1 0 100%!important}#chbl{min-height:40px;padding:4px 14px;font-size:14px;color:#f0b9ac}#fsir .note{margin:-2px 4px 9px;font-size:14.5px}
.blb{display:flex;align-items:center;justify-content:space-between;min-height:48px;padding:6px 14px 6px 16px;border-radius:18px;font-size:15.5px;font-weight:650;text-align:left}.blb .chv{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2.300}
#rvq{display:grid;''')
open('page.html','w').write(h)
