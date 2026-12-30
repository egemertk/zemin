h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,b)
# --- web surumu: baglanti
r('async function room(){if(RM)return RM;if(!window.claude?.use)return null;','const WEB=!window.claude;\nasync function room(){if(RM)return RM;if(WEB)return RM=await mqRoom();if(!window.claude?.use)return null;')
r('const NOROOM="Online bağlantı kurulamadı. Claude hesabıyla giriş yapmış ve bu sayfaya davet edilmiş olman gerekir.";','''const NOROOM=WEB?"Online bağlantı kurulamadı. İnternetini kontrol edip tekrar dene.":"Online bağlantı kurulamadı. Claude hesabıyla giriş yapmış ve bu sayfaya davet edilmiş olman gerekir.";
/* web sürümü: iki açık mesaj sunucusuna birden bağlanır, biri çökse de maç sürer. Durum her 7 saniyede yinelenir, kaybolan mesaj kendini onarır */
const HOSTS=window.ZEMIN_HOSTS||["wss://broker.emqx.io:8084/mqtt","wss://broker.hivemq.com:8884/mqtt"],TOP="zemin-oyun-9k4t/1/";
async function mqRoom(){if(!window.mqtt)await new Promise((ok,no)=>{const s=document.createElement("script");s.src="mqtt.min.js";s.onload=ok;s.onerror=no;document.head.append(s)}).catch(()=>{});if(!window.mqtt)return null;
 const id=crypto.randomUUID?.()||Math.random().toString(36).slice(2)+Date.now(),rooms=new Map,cs=HOSTS.map(u=>mqtt.connect(u,{clientId:"zmn"+Math.random().toString(16).slice(2,14),reconnectPeriod:2500,connectTimeout:9000,keepalive:30,clean:true}));
 const up=()=>cs.some(c=>c.connected);for(const c of cs){c.on("error",()=>{});c.on("connect",()=>{for(const[t,R]of rooms){c.subscribe(t,{qos:1});R.send()}});c.on("message",(t,b)=>{if(b.length>12000)return;let d;try{d=JSON.parse(b.toString())}catch{return}const R=rooms.get(t);if(R&&d&&typeof d.id==="string"&&d.id!==id)R.got(d)})}
 for(let k=0;k<100&&!up();k++)await new Promise(q=>setTimeout(q,100));if(!up()){cs.forEach(c=>c.end(true));return null}
 return{id,join:async name=>{const t=TOP+name,P=new Map;let me={},cb=null,n=0;const fire=()=>cb?.({peers:[{peer:id,sameTab:true,presence:me,updatedAt:0},...P.values()]}),R={send:x=>{const m=JSON.stringify({id,n:++n,p:me,...x});for(const c of cs)if(c.connected)c.publish(t,m,{qos:1})},
  got:d=>{const o=P.get(d.id);if(d.bye){if(P.delete(d.id))fire();return}if(!Number.isInteger(d.n)||o&&d.n<=o.n||!d.p||typeof d.p!=="object")return;if(!o){if(P.size>200)return;setTimeout(R.send,60+Math.random()*200)}const same=o&&JSON.stringify(o.presence)===JSON.stringify(d.p);P.set(d.id,{peer:d.id,sameTab:false,presence:d.p,n:d.n,seen:Date.now(),updatedAt:same?o.updatedAt:Date.now()});if(!same)fire()}};
  rooms.set(t,R);for(const c of cs)if(c.connected)c.subscribe(t,{qos:1},()=>R.send());const iv=setInterval(()=>{R.send();let k=0;for(const[i,p]of P)if(Date.now()-p.seen>24000){P.delete(i);k=1}if(k)fire()},7000);
  return{presence:async p=>{me={...me,...p};R.send();fire()},onPeers:f=>{cb=f;setTimeout(fire,0);return()=>{cb=null}},leave:async()=>{clearInterval(iv);R.send({bye:1});rooms.delete(t);for(const c of cs)if(c.connected)c.unsubscribe(t)}}}}}''')
# --- kod ile katilma, davet linki
i=h.index('$("jf").onsubmit=');j=h.index('/* yayın */',i)
h=h[:i]+'''async function joinCode(c,quiet){closeNet();G=null;const id=++run;Q={code:c,role:"g",no:0,want:0,cfg:null};lobby(quiet||`Masa ${c}`,quiet?"Rakip bulundu, maç başlıyor.":"Masa aranıyor.","");if(await enter()){pub();setTimeout(()=>{if(run===id&&Q&&!Q.no)fail("Bu kodla açık bir masa bulunamadı. Arkadaşının uygulaması açık mı?")},14000)}}
$("jf").onsubmit=e=>{e.preventDefault();keepIn();save();const c=$("jc").value.trim().toLocaleUpperCase("en");if(!/^[A-Z0-9]{5}$/.test(c)){$("nerr").textContent="Masa kodu 5 karakter olmalı.";return}joinCode(c)};
$("lshare").onclick=async()=>{const u=location.href.split("#")[0]+"#masa-"+$("lcode").textContent,t="Zemin'de masa açtım, gel oynayalım: ";try{if(navigator.share)await navigator.share({title:"Zemin",text:t,url:u});else{await navigator.clipboard.writeText(t+u);$("lshare").textContent="Link kopyalandı"}}catch{}};
/* rastgele rakip: bekleyenler ortak odada görünür, kimliği küçük olan masayı açıp diğerini çağırır */
let LB=null;async function quick(){keepIn();save();closeNet();G=null;const id=++run;lobby("Rastgele rakip","Rakip aranıyor. 6×6 tahta, 5+3 süre.","");const r=await room();if(id!==run)return;if(!r)return fail(NOROOM);const L=await r.join("lobi");if(id!==run)return L.leave();LB=L;const t0=Date.now();let done=false;L.presence({w:1});
 const off1=L.onPeers(({peers})=>{if(done||id!==run)return;const o=peers.filter(p=>!p.sameTab&&p.presence.w);const inv=o.find(p=>p.presence.inv?.to===r.id&&/^[A-Z0-9]{5}$/.test(p.presence.inv.code));if(inv){done=true;off1();LB=null;L.leave();return joinCode(inv.presence.inv.code,"Rastgele rakip")}
  if(Date.now()-t0<900)return setTimeout(()=>L.presence({}),950);const y=o.filter(p=>!p.presence.inv&&p.peer>r.id).sort((a,b)=>a.peer<b.peer?-1:1)[0];if(!y)return;done=true;const code=mk();L.presence({inv:{to:y.peer,code}});off1();LB=null;setTimeout(()=>L.leave(),9000);
  const s=setup(6,mk());hostWith({pos:encP(s),map:"",tc:"5+3",help:0,side:+(Math.random()<.5)},code,"Rakip bulundu, maç başlıyor.");const me=run;setTimeout(()=>{if(run===me&&Q?.code===code&&!G)quick()},13000)})}
$("quick").onclick=quick;
'''+h[j:]
i=h.index('async function hostNet(');j=h.index('async function joinCode(',i)
h=h[:i]+'''async function hostWith(cfg,k,t){closeNet();run++;Q={code:k,role:"h",no:1,want:0,cfg};lobby(t?"Rastgele rakip":"Masa açıldı",t||"Bu kodu ya da linki arkadaşına gönder. O katılınca maç başlar.",t?"":k);if(await enter())pub()}
function hostNet(s,code){const c=U.cfg;$("lcopy").textContent="Kodu kopyala";return hostWith({pos:encP(s),map:code,tc:c.tc,help:+c.help,side:c.side==="r"?+(Math.random()<.5):+(c.side==="b")},mk())}
'''+h[j:]
r('$("lcopy").hidden=!c;','$("lcopy").hidden=!c;$("lshare").hidden=!c||!WEB;')
r('<button id="lcopy">Kodu kopyala</button>','<button id="lshare" class="main" hidden>Davet linki gönder</button><button id="lcopy">Kodu kopyala</button>')
r('function closeNet(){','function closeNet(){try{LB?.leave()}catch{}LB=null;')
r('<div id="joinbox" hidden>','<div id="joinbox" hidden><button id="quick" hidden style="width:100%;min-height:52px">Rastgele rakip bul</button>')
r('style="margin-top:12px">Online oynamak için','id="jnote" style="margin-top:12px">Online oynamak için')
r('$("joinbox").hidden=!net;','$("joinbox").hidden=!net;$("quick").hidden=!WEB;if(WEB)$("jnote").textContent="Bağlantılar herkese açık bir mesaj sunucusundan geçer. Takma ad kullan, gerçek bilgilerini yazma.";')
# --- yukleme ve guncelleme
r('<div id="cards"></div>','<div id="upd" hidden><span>Güncelleme var</span><button id="updb" class="main">Yenile</button></div><button id="inst" hidden>Telefona yükle</button><p id="ios" class="note" hidden>iPhone\'a yüklemek için Safari\'de Paylaş, sonra Ana Ekrana Ekle.</p><div id="cards"></div>')
r('#cards{display:grid;gap:10px;grid-template-columns:1fr 1fr}','#upd{display:flex;align-items:center;gap:10px;background:#46616f;border-radius:8px;padding:8px 8px 8px 14px;font-weight:650}#upd span{flex:1}#cards{display:grid;gap:10px;grid-template-columns:1fr 1fr}')
r('const h=window.claude?.hot;','''if(WEB){let wait=null,re=false;const sa=matchMedia("(display-mode:standalone)").matches||navigator.standalone,see=w=>{wait=w;$("upd").hidden=false};
 if("serviceWorker"in navigator){navigator.serviceWorker.register("sw.js",{updateViaCache:"none"}).then(g=>{if(g.waiting&&navigator.serviceWorker.controller)see(g.waiting);g.addEventListener("updatefound",()=>{const w=g.installing;w?.addEventListener("statechange",()=>{if(w.state==="installed"&&navigator.serviceWorker.controller)see(w)})});const chk=()=>document.hidden||g.update().catch(()=>{});addEventListener("visibilitychange",chk);setInterval(chk,18e5)}).catch(()=>{});navigator.serviceWorker.addEventListener("controllerchange",()=>{if(re)location.reload()})}
 $("updb").onclick=()=>{re=true;save();$("updb").textContent="Yenileniyor";wait?.postMessage("go");setTimeout(()=>location.reload(),2500)};
 let ip=null;addEventListener("beforeinstallprompt",e=>{e.preventDefault();ip=e;$("inst").hidden=false});$("inst").onclick=async()=>{if(!ip)return;ip.prompt();await ip.userChoice;ip=null;$("inst").hidden=true};addEventListener("appinstalled",()=>$("inst").hidden=true);if(!sa&&/iPhone|iPad/.test(navigator.userAgent))$("ios").hidden=false;
 const inv=()=>{const m=/^#masa-([A-Za-z0-9]{5})$/.exec(location.hash);if(m){history.replaceState(null,"",location.pathname);U.cfg.opp="net";setTimeout(()=>joinCode(m[1].toUpperCase()),50)}};addEventListener("hashchange",inv);setTimeout(inv,0)}
const h=window.claude?.hot;''')
r('Buildlenmis' if False else '<meta name="viewport" content="width=device-width,initial-scale=1">','<meta name="viewport" content="width=device-width,initial-scale=1"><!--WEBHEAD-->')
open('page.html','w').write(h)
