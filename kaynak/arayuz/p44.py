# online puan, lig, jeton, harita penceresi, maça dön şeridi, internet uyarısı, şah dalgası
import re
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:100]);h=h.replace(a,b)
Y=open('mate21.txt').read()
def y(a,b):
    global Y
    assert Y.count(a)==1,(Y.count(a),a[:80]);Y=Y.replace(a,b)
# --- şah: eski dalga geri, şah çatlar ya da devrilir, kırmızı yalnız matta ve yalnız şahın karesinde
y('H.innerHTML=disc(t?2:-2)','H.innerHTML=brk(t?-2:2,s.s[k])')
y('let A,B,K0,K1;','let A,B,K0,K1,K2;const kv=t?-2:2,CH=!!U.ch,half=c=>`<g clip-path="url(#${c})">${disc(kv)}</g>`;')
y('[A,B,K0,K1]=await','[A,B,K0,K1,K2]=await')
y('svgImg(disc(t?-2:2),"-40 -40 80 80",Math.round(80*q)),svgImg(disc(t?2:-2),"-40 -40 80 80",Math.round(160*q))','svgImg(disc(kv),"-40 -40 80 80",Math.round(80*q)),svgImg(CH?disc(kv).replace(/^<ellipse[^>]*>/,""):half("bkl"),"-40 -40 80 80",Math.round(80*q)),svgImg(CH?"<g/>":half("bkr"),"-40 -40 80 80",Math.round(80*q))')
y('Array.from({length:30}','Array.from({length:pw>.8?30:14}')
y('let t0=0,hit=false;','let t0=0,hit=false,sk=false;const stop=()=>{sk=true};addEventListener("pointerdown",stop,true);')
y('||e>E||','||e>E||sk||');y('cv.remove();','cv.remove();removeEventListener("pointerdown",stop,true);')
i=Y.index("  if(on&&z<.12){");j=Y.index("  if(on&&z<.5){");Y=Y[:i]+'''  if(on&&pw>.8&&z<1){const v=Math.sin(Math.min(1,z/.14)*1.571)*(1-z)*(.78+.22*Math.cos(z*19)),R=c.createRadialGradient(kx,ky,4,kx,ky,42);R.addColorStop(0,"#ff5a3c");R.addColorStop(.55,"#e0301c");R.addColorStop(1,"#8c1410");c.save();c.globalAlpha=v;c.fillStyle=R;c.beginPath();c.roundRect(kx-29,ky-29,58,58,4);c.fill();c.restore()}
'''+Y[j:]
i=Y.index("  if(!on){const p=e/F");j=Y.index(" el.classList.add(\"fx\")")
Y=Y[:i]+'''  if(!on){const p=e/F;kg(K0,kx+Math.sin(e*.16)*2.2*p,ky,1+p*.06,1-p*.06)}
  else{for(const o of SH){const x=o.x+o.vx*z*(1-z*.25),y=o.y+o.vy*z+560*z*z,m=Math.max(0,1-z/.92);if(!m)continue;c.save();c.translate(x,y);c.rotate(o.a+o.w*z);c.fillStyle=o.c;c.beginPath();for(let i=0;i<o.n;i++){const a=i/o.n*6.283,l=o.r*(i%2?.75:1)*Math.min(1,m*1.8);c.lineTo(Math.cos(a)*l,Math.sin(a)*l)}c.fill();c.restore()}
   if(CH){const p=Math.min(1,z/.34),a=76*p*p+(z>.34?Math.exp(-(z-.34)*9)*Math.sin((z-.34)*26)*-9:0);c.save();c.globalAlpha=.4;c.fillStyle="#000";c.beginPath();c.ellipse(kx+2*p,ky+22-9*p,17+7*p,5+3*p,0,0,7);c.fill();c.restore();kg(K1,kx-3*p,ky+3*p,1,1,a*Math.PI/180)}
   else{const v=1-Math.exp(-z*13)*Math.cos(z*24);kg(K1,kx-3.5*v,ky,1,1,-7*v*Math.PI/180);kg(K2,kx+4*v,ky+1.5*v,1,1,9*v*Math.PI/180)}}};
'''+Y[j:]
i=h.index('/* mat: şah titrer');j=h.index('$("end").onclick=e=>{')
h=h[:i]+"/* maç sonu: şah çatlar ya da devrilir, sarsıntı tahtaya dalga dalga yayılır. Matta tam güç ve yalnız şahın karesinde kırmızı parıltı, pes ve sürede daha hafif. Dokununca geçer */\n"+Y+h[j:]
r('g.fell=t;if(ok()){draw();mateFx(t,why==="mat"||soft?1:.55)}},wait)','if(ok()){draw();g.fxT=Date.now()+(calm?0:1700);mateFx(t,why==="mat"||soft?1:.55)}g.fell=t;if(calm)draw()},wait)')
# --- css
r('/* karar turu */','''/* karar turu */
.clk.fst{flex-direction:column;gap:1px!important;padding-block:5px!important}.clk.fst::before{font-size:11px!important;line-height:1}.bdg{width:17px;height:19px;vertical-align:-4px;margin-right:4px}
#ttl.mp{cursor:pointer}#ttl.mp::after{content:"?";display:inline-grid;place-items:center;width:20px;height:20px;margin-left:8px;border-radius:50%;background:#ffffff24;font:700 13px/1 Archivo,sans-serif;vertical-align:2px}
#mpd{border-radius:30px;background:linear-gradient(#2d3642,#1b2028)}#mpd p{margin:8px 0 14px;font-size:15.5px;line-height:1.42;color:#d9dfe2}#mpd b.kd{display:block;text-align:center;font:800 34px/1.2 Archivo,sans-serif;letter-spacing:.08em;margin:10px 0 2px}#mpd div{display:grid;gap:9px}#mpd button{min-height:50px;border-radius:22px;font-weight:700;border:0;background:linear-gradient(#475464,#313b47)}#mpd .main{background:linear-gradient(#ffdc86,#e9a828);color:#2a1b02}
#olg{display:flex;align-items:center;gap:15px;margin:14px 0 10px;padding:15px 17px;border-radius:26px;background:radial-gradient(130% 130% at 10% 0,color-mix(in srgb,var(--c) 80%,#fff 6%),color-mix(in srgb,var(--c) 45%,#14171d) 65%);box-shadow:0 1px 0 #ffffff33 inset,0 12px 22px -12px #000}#olg .bdg{width:58px;height:66px;margin:0;flex:none}#olg div{flex:1;min-width:0}#olg b{display:block;font-size:22px;line-height:1.2;font-weight:800}#olg small{display:block;font-size:14px;color:#ffffffd9}#olg i{display:block;height:8px;border-radius:4px;background:#0006;overflow:hidden;margin:8px 0 6px}#olg i i{height:100%;margin:0;background:#ffd36b;border-radius:4px}
#fsir{margin:4px 0 16px}#fsir h3{margin:14px 4px 8px;font-size:15px;color:#b3c1c8}#fsir div{display:flex;align-items:center;gap:10px;padding:10px 14px;margin-bottom:6px;border-radius:17px;background:#20262f;font-size:16px}#fsir .ben{background:linear-gradient(110deg,#2b6078,#1d3442)}#fsir em{font-style:normal;font-weight:800;width:22px;color:#b3c1c8}#fsir span{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:650}#fsir .bdg{width:22px;height:25px;margin:0}
#chq{flex-wrap:wrap;overflow:visible!important}#chcode{width:100%;margin:6px 0 2px;text-transform:uppercase}
#ltb::before{content:"";position:absolute;z-index:-1;inset:-7px -18px -7px;background:var(--bg)}
@media(max-width:759px) and (max-height:700px){#game:not(.rv):has(#ubr:not([hidden])) #cyc{display:none}#game:not(.rv) .row{width:calc(100vw - 12px);margin-left:calc(50% - 50vw + 6px)}#game:not(.rv) #lgb{height:28px}#game:not(.rv) #lgb #log{min-height:28px}body:not(.done) #game:not(.rv) #side{gap:7px!important}#game:not(.rv) #wrap,#game:not(.rv):has(#ubr:not([hidden])) #wrap{max-width:min(560px,max(250px,calc(100svh - 338px)))!important}}''')
# --- online puan ve lig
r('/* maçı iptal ettiren oyuncuya bekleme:','''/* online puan: tek puan, bot puanından ayrı. Lig puana göre çıkar, inerken 40 puanlık pay vardır. Puan cihazda ve hesapta durur, sunucu gelince oraya taşınır */
const OL=[["Toprak",0,"#8a6244"],["Taş",560,"#7b858e"],["Bronz",660,"#b0713a"],["Gümüş",780,"#9fb0bb"],["Altın",920,"#d49e2c"],["Elmas",1080,"#4fa6c0"]],orN=()=>U.og?U.or:500,tierOf=(p,c=0)=>{let t=0;OL.forEach((x,i)=>{if(p>=x[1])t=i});return t<c&&p>=OL[c][1]-40?c:t},
 bdg=(t,p)=>`<svg class="bdg" viewBox="0 0 34 38" role="img" aria-label="${OL[t][0]} ligi"><path d="M17 1.500l14 5v12c0 9-6 15-14 18C9 33.500 3 27.500 3 18.500v-12z" fill="${OL[t][2]}" stroke="#fff" stroke-opacity=".55" stroke-width="2"/><path d="M17 1.500l14 5v12c0 9-6 15-14 18z" fill="#000" opacity=".16"/><path d="M8.500 24V13.500l5 4L17 10l3.500 7.500 5-4V24z" fill="#fff" opacity=".93"/></svg>`,
 sameN=f=>PAST.filter(m=>m.mode==="net"&&m.of===f&&Number.isFinite(m.od)&&Math.floor((m.at-new Date().getTimezoneOffset()*6e4)/864e5)===day()).length;
const eloD=(sc,o)=>{const p=orN();return Math.max(100,p+Math.round(((U.og||0)<10?40:24)*(sc-1/(1+10**((o-p)/400)))))-p};
function onAdd(d,w){U.or=orN()+d;U.og=(U.og||0)+1;U.ow=(U.ow||0)+(w?1:0);U.ot=tierOf(U.or,U.ot||0)}
function onRate(w){const n=G.net,t0=U.ot||0;if(!n.cfg?.rt)return" Puansız maç.";if(G.hist.length<2||!n.fid)return"";if(sameN(n.fid)>=3)return" Bugün bu kişiyle 3 puanlı maç doldu, bu maç puansız.";const d=eloD(w<0?.5:w===G.me?1:0,n.oor||500);onAdd(d,w===G.me);G.od=d;beatNow();return` Online puanın ${U.or} (${d<0?"−":"+"}${Math.abs(d)}).${U.ot>t0?` ${OL[U.ot][0]} ligine çıktın!`:U.ot<t0?` ${OL[U.ot][0]} ligine indin.`:""}`}
/* maçtan jeton: rastgele haritada, günde en çok 10. Botta puanlı maçta mat; onlinede en az 10 hamlelik her galibiyet ya da mat */
const jDay=()=>PAST.filter(m=>m.jt&&Math.floor((m.at-new Date().getTimezoneOffset()*6e4)/864e5)===day()).length;
function onCoin(w,y){if(w!==G.me||G.gate!==undefined||jDay()>=10)return 0;const ok=G.mode==="ai"?y==="mat"&&G.rated&&G.rnd:G.mode==="net"&&G.net.cfg?.rd&&(y==="mat"||G.hist.length>=10);if(!ok)return 0;U.jw=(U.jw||0)+1;G.jt=1;return 1}
/* sonuç sonradan değişirse puan ve jeton da düzeltilir */
function onFix(w,m){if(G.od!==undefined){U.or-=G.od;U.og--;if(G.won1)U.ow--;const d=eloD(w<0?.5:w===G.me?1:0,G.net.oor||500);onAdd(d,w===G.me);G.od=d;if(m)m.od=d}G.won1=w===G.me;if(G.jt&&w!==G.me){U.jw--;G.jt=0;if(m)delete m.jt}save()}
/* dönülmeyen online maç kaybedilmiş sayılır */
const abL=()=>{const c=U.cur;return c?.mode==="net"&&c.la?60-(Date.now()-c.la)/1000:-1};
function abandon(c){U.cur=null;const n=c.net||{},k=c.log?.length||0;if(k>=2){const m={id:c.la.toString(36)+"x",at:c.la,mode:"net",lv:0,me:c.me,start:c.start,log:c.log.map(x=>x[0]),win:1-c.me,why:"kopma",tc:c.tc?.k||"0",rated:false,d:0,opp:n.opp||"",of:n.fid||""};if(n.cfg?.rt&&n.fid&&sameN(n.fid)<3){const d=eloD(0,n.oor||500);onAdd(d,false);m.od=d}PAST.unshift(m);if(PAST.length>100)PAST.length=100;pastSave();accPush()}save();tip(k>=2?"Maça dönmediğin için kaybettin":"Dönmediğin maç iptal oldu")}
setInterval(()=>{if(!U.cur?.la)return;if(abL()<=0){abandon(U.cur);if(!$("home").hidden)home()}waitLook()},500);
addEventListener("pagehide",()=>{if(G?.mode==="net"&&!G.over&&!G.wait&&!G.arch){save();if(U.cur){U.cur.la=Date.now();try{localStorage.setItem(KEY,JSON.stringify(U))}catch{}}}});
/* internet yoksa online açılmaz */
const netOk=()=>navigator.onLine!==false&&(!RM?.raw||RM.raw.live().length>0),noNet=()=>{if(netOk())return false;tip("İnternet bağlantın yok. Online oynamak için internete bağlan.",1);return true};
/* maçı iptal ettiren oyuncuya bekleme:''')
r('ip=why2==="iptal";if(ip){ttl="Maç iptal";x=G.pt||""}else keepGame(r0);','ip=why2==="iptal";let jw=0;if(ip){ttl="Maç iptal";x=G.pt||""}else{if(G.mode==="net"){x+=onRate(w);G.won1=w===G.me}if(duel())jw=onCoin(w,why2);keepGame(r0)}')
r('<p id="ewhy">${reason}${x}</p><div class="btn"><button class="main" data-e="rev">','<p id="ewhy">${reason}${x}</p>${won(jw)}<div class="btn"><button class="main" data-e="rev">')
r("vi=-1;if(why2!==\"mat\")draw();arts(e);","vi=-1;if(why2!==\"mat\")draw();arts(e);if(jw){const g=G;setTimeout(()=>G===g&&pay(1,e),1500)}")
r('of:G.net?.fid||"",...packClk()','of:G.net?.fid||"",...(G.od!==undefined?{od:G.od}:{}),...(G.jt?{jt:1}:{}),...packClk()')
r('if(m){m.win=w;m.why=y;pastSave();accPush()}','onFix(w,m);if(m){m.win=w;m.why=y;pastSave();accPush()}')
r('const save=()=>{if(','const save=()=>{if(G&&U.cur?.la&&U.cur.mode==="net"&&!G.wait&&!G.arch&&KEEP.includes(G.mode))abandon(U.cur);if(')
r('code:G.code,free:G.free,gate:G.gate,thr:G.thr,tc:G.tc,clk:live()','code:G.code,rnd:G.rnd,free:G.free,gate:G.gate,thr:G.thr,tc:G.tc,clk:live()')
r('$("resume").onclick=async()=>{const c=U.cur,s=decP(c.start);','$("resume").onclick=async()=>{const c=U.cur;if(!c)return;if(c.la){if(abL()<=0){abandon(c);return home()}if(noNet())return;delete c.la}const s=decP(c.start);')
r('code:c.code,free:c.free,gate:c.gate','code:c.code,rnd:c.rnd,free:c.free,gate:c.gate')
r('busy=false;G=null;show(LT)}/*','busy=false;G=null;if(U.cur?.mode==="net"&&!U.cur.la){U.cur.la=Date.now();save()}show(LT);waitLook()}/*')
r('show("home");if((d?.on||back)&&U.cur)$("resume").click()}','show("home");if(U.cur?.la&&abL()<=0){abandon(U.cur);home()}if((d?.on||back)&&U.cur)$("resume").click()}')
r('function waitLook(){const e=$("wait"),w=waiting()&&$("lobby").hidden,rdy=!!Q?.rdy;','function waitLook(){const e=$("wait"),ab=!waiting()?Math.ceil(abL()):0;$("wx").hidden=ab>0;if(ab>0){e.hidden=!$("game").hidden;e.classList.remove("rdy");$("wtx").innerHTML=`<b>Maçın sürüyor</b><small>${ab} saniye içinde dön${(U.cur.log?.length||0)<2?", yoksa iptal olur":", yoksa kaybedersin"}</small>`;$("wgo").textContent="Maça dön";return}const w=waiting()&&$("lobby").hidden,rdy=!!Q?.rdy;')
r('$("wgo").onclick=()=>{','$("wgo").onclick=()=>{if(!waiting()&&U.cur?.la)return $("resume").click();')
# --- cfg: harita kodu, puanlı, rastgele
r('Q.cfg={pos:String(o.cfg.pos),tc:String(o.cfg.tc),side:+!!o.cfg.side,help:0};','Q.cfg={pos:String(o.cfg.pos),tc:String(o.cfg.tc),side:+!!o.cfg.side,help:0,map:mpC(o.cfg.map),rt:+!!o.cfg.rt,rd:+!!o.cfg.rd};')
r('function netStart(){','const mpC=c=>typeof c==="string"&&/^[\\p{L}\\d]{1,6}$/u.test(c)?c:"";function netStart(){if(U.cur?.la&&U.cur.mode==="net")abandon(U.cur);')
r('rated:false,free:false,code:"",tc,hist:[],over:false,seen:{},s,net:{','rated:false,free:false,code:mpC(Q.cfg.map),tc,hist:[],over:false,seen:{},s,net:{')
r('(U.cfg.map==="c"?Promise.resolve(decP(Q.cfg.pos)):ask("setup",null,{N:decP(Q.cfg.pos).N,code:mk()})).then(s=>{if(id===run){Q.cfg.pos=encP(s);netStart();}})','{const nc=mk(),cu=!Q.cfg.map;(cu?Promise.resolve(decP(Q.cfg.pos)):ask("setup",null,{N:decP(Q.cfg.pos).N,code:nc})).then(s=>{if(id===run){Q.cfg.pos=encP(s);if(!cu){Q.cfg.map=nc;Q.cfg.rd=1}netStart()}})}')
r('want:Q.want||g?.net.want||0,rj:','or:orN(),want:Q.want||g?.net.want||0,rj:')
r('G.net.fid=o.fid;','G.net.fid=o.fid;if(!G.over&&Number.isFinite(o.or))G.net.oor=Math.max(100,Math.min(3000,Math.round(o.or)));')
r('return hostWith({pos:encP(s),map:code,tc:c.tc,help:0,','return hostWith({pos:encP(s),map:code,rt:+(!!code&&c.rt!=="0"),rd:+(c.map==="r"),tc:c.tc,help:0,')
r('S0=await ask("setup",null,{N:z||6,code:mk()});','S0=await ask("setup",null,{N:z||6,code:S0c=mk()});');r('let S0=null;if(!bg)','let S0=null,S0c="";if(!bg)')
r('s=S0?.N===zz?S0:setup(zz,mk());hostWith({pos:encP(s),map:"",tc:qt,help:0,','sc=S0?.N===zz?S0c:mk(),s=S0?.N===zz?S0:setup(zz,sc);hostWith({pos:encP(s),map:sc,rt:1,rd:1,tc:qt,help:0,')
r('const s6=await ask("setup",null,{N:6,code:mk()});invite(p,{pos:encP(s6),map:"",tc:"5+3",help:0,side:+(Math.random()<.5)},"6|5+3")','const mc=mk(),s6=await ask("setup",null,{N:6,code:mc});invite(p,{pos:encP(s6),map:mc,rt:1,rd:1,tc:"5+3",help:0,side:+(Math.random()<.5)},"6|5+3|p")')
r('const s7=await ask("setup",null,{N:+CC.size,code:mk()}),cfg={pos:encP(s7),map:"",tc:CC.tc,help:0,side:+(Math.random()<.5)};if(p)invite(p,cfg,CC.size+"|"+CC.tc);','const mc=CC.code||mk(),s7=await ask("setup",null,{N:+CC.size,code:mc}),cfg={pos:encP(s7),map:mc,rt:+(CC.rt==="1"),rd:+!CC.code,tc:CC.tc,help:0,side:+(Math.random()<.5)};if(p)invite(p,cfg,CC.size+"|"+CC.tc+(cfg.rt?"|p":"|x")+(CC.code?"|"+CC.code:""));CC.code="";if(!p);')
r('CC={size:"6",tc:"5+3"};','CC={size:"6",tc:"5+3",rt:"1",code:""};')
r('.map(k=>[k,tcN(k)]),CC.tc);$("chn")','.map(k=>[k,tcN(k)]),CC.tc)+pick("rt","Puan",[["1","Puanlı"],["0","Puansız"]],CC.rt)+`<label class="note" for="chcode">Harita kodu, boşsa rastgele</label><input id="chcode" maxlength="6" autocomplete="off" placeholder="Rastgele" value="${esc(CC.code)}">`;$("chn")')
r('$("cho").onclick=e=>{','const ccIn=()=>{if($("chcode"))CC.code=mpC($("chcode").value.trim().toLocaleUpperCase("tr"))};$("cho").onclick=e=>{ccIn();')
r('$("chg").onclick=async()=>{','$("chg").onclick=async()=>{ccIn();if(noNet())return;')
r('/^([67])\\|(3\\+2|5\\+3|10\\+5|m3)$/','/^([67])\\|(3\\+2|5\\+3|10\\+5|m3)(?:\\|([px]))?(?:\\|([\\p{L}\\d]{1,6}))?$/u')
r(', renkler rastgele.`','${S?.[3]==="p"?", puanlı":S?.[3]==="x"?", puansız":""}${S?.[4]?`, harita ${S[4]}`:""}, renkler rastgele.`')
# --- form: puanlı seçimi
r('+(c.map==="c"?"":pick("size"','+(c.opp==="net"&&c.map!=="c"?pick("rt","Puan",[["1","Puanlı"],["0","Puansız"]],c.rt||"1"):"")+(c.map==="c"?"":pick("size"')
r('"Online maçlar puanını değiştirmez."','"Rastgele rakiple maçlar online puanını değiştirir. Aynı kişiyle günde 3 maç puanlı sayılır."')
# --- internet
r('async function quick(bg){bg=bg===true;','async function quick(bg){bg=bg===true;if(!bg&&noNet())return;')
r('async function hostWith(cfg,k,t,bg){','async function hostWith(cfg,k,t,bg){if(!bg&&noNet())return;')
r('async function joinCode(c,quiet,bg){','async function joinCode(c,quiet,bg){if(!bg&&noNet())return;')
r('const f=()=>{if($("lobby").hidden)return clearInterval(lbT);','const f=()=>{if($("lobby").hidden)return clearInterval(lbT);if(LB&&!netOk())return $("lchp").innerHTML="<span>İnternet bağlantın yok, gelince arama sürecek</span>";')
# --- sansür: yalnız chess.com ve lichess.org
r('(\\/\\S*|(?![\\p{L}\\d]))/giu,"[link gizlendi]")','(\\/\\S*|(?![\\p{L}\\d]))/giu,m=>/^(https?:\\/\\/)?(www\\.)?(chess\\.com|lichess\\.org)(\\/[\\w\\-\\/]*)?[.,!?]?$/i.test(m)?m:"[link gizlendi]")')
# --- satır: rozet ve online puan
r('esc(who(t))}<small>${G.mode==="ai"','G.mode==="net"&&!G.arch?bdg(t===G.me?U.ot||0:tierOf(G.net.oor||500)):""}${esc(who(t))}<small>${G.mode==="ai"')
r('G.mode==="two"&&!G.names?"":t?"Siyah":"Beyaz"}</small>','G.mode==="two"&&!G.names?"":G.mode==="net"&&!G.arch&&G.net.cfg?.rt?`${t===G.me?orN():G.net.oor||500} puan${G.over&&t===G.me&&G.od!==undefined?` <em class="${G.od<0?"dn":"up"}">${G.od<0?"−":"+"}${Math.abs(G.od)}</em>`:""}`:t?"Siyah":"Beyaz"}</small>')
# --- başlık ve harita penceresi
r('G.mode==="net"?`Masa ${G.net.code}`:G.free','G.mode==="net"&&!G.code?`Masa ${G.net.code}`:G.free')
r('chBtn();$("nav").hidden=les;','chBtn();{const mp=!!G.code&&KEEPS()&&!G.arch&&G.gate===undefined;$("ttl").classList.toggle("mp",mp);if(mp){$("ttl").setAttribute("role","button");$("ttl").tabIndex=0}else{$("ttl").removeAttribute("role");$("ttl").removeAttribute("tabindex")}}$("nav").hidden=les;')
r('<dialog id="bkd">','<dialog id="mpd"><h2 style="font-size:24px;margin:0">Harita kodu</h2><b class="kd" id="mpc"></b><p id="mpt"></p><div><button id="mpa" class="main">Bu haritada bota karşı oyna</button><button id="mpf">Bu haritada arkadaşımla oyna</button><button id="mps">Haritanın linkini gönder</button><button id="mpx">Kapat</button></div></dialog><dialog id="bkd">')
r('/* canlı maçtan çıkarken sorulur;','''/* harita kodu: aynı kod ve aynı tahta boyu her cihazda aynı dizilişi kurar */
let MP=null;$("ttl").onclick=()=>{if(!$("ttl").classList.contains("mp"))return;const N=G.s.N,lv=!G.over;MP={c:G.code,N};$("mpc").textContent=G.code;$("mpt").textContent=`Her tahta dizilişinin bir kodu var. Bu kodu ${N}×${N} tahtayla giren herkes aynı dizilişte oynar. Yenildiğin haritayı arkadaşınla yeniden deneyebilirsin.`;$("mpa").hidden=$("mpf").hidden=lv&&G.mode==="net";$("mpd").showModal()};$("ttl").onkeydown=e=>{if(e.key==="Enter")$("ttl").click()};
$("mpx").onclick=()=>$("mpd").close();$("mpa").onclick=()=>{$("mpd").close();mapGo(MP.c,MP.N)};function mapGo(c,N){if(G)leave();Object.assign(U.cfg,{map:"k",code:c,size:N});openNew("ai")}
$("mpf").onclick=()=>{$("mpd").close();CC.code=MP.c;CC.size=String(MP.N);leave();show("frs");tip(FR().length?`Arkadaşına meydan oku, harita ${MP.c} hazır`:"Önce bir arkadaş ekle, harita kodu hazır bekliyor")};
$("mps").onclick=()=>shareText(`Zemin'de ${MP.c} haritasını (${MP.N}×${MP.N}) bir de sen dene: `,SITE+`#har-${MP.N}-${encodeURIComponent(MP.c)}`,"Haritanın linki kopyalandı");
/* canlı maçtan çıkarken sorulur;''')
r('const inv=()=>{if(location.hash.startsWith("#ark-"))','const inv=()=>{const hm=/^#har-([67])-(.+)$/.exec(location.hash);if(hm){let c="";try{c=mpC(decodeURIComponent(hm[2]))}catch{}history.replaceState(null,"",location.pathname);if(c)setTimeout(()=>mapGo(c,+hm[1]),50);return}if(location.hash.startsWith("#ark-"))')
r('rated:c.opp==="ai"&&!pos&&c.kind!=="u",','rated:c.opp==="ai"&&!pos&&c.kind!=="u",rnd:c.map==="r"&&!again,')
# --- jeton toplamı, hesap birleştirme
r('+lvC()*JLVL+(U.dc||0)}','+lvC()*JLVL+(U.dc||0)+(U.jw||0)}')
r('"av","ids","fr","dc","own"],','"av","ids","fr","dc","own","or","og","ow","ot","jw"],')
r('const s=n(a,"day")-n(b,"day")','''const oz=n(a,"og")-n(b,"og")||n(a,"or")-n(b,"or"),[op,oq]=oz>=0?[a,b]:[b,a],O={or:n(op,"og")?n(op,"or"):500,og:n(op,"og"),ow:n(op,"ow")},oh=new Set(op.P.map(m=>m.id)),of=op.P.length>=100?Math.min(...op.P.map(m=>m.at)):0;for(const m of oq.P)if(okM(m)&&Number.isFinite(m.od)&&!oh.has(m.id)&&m.at>of){O.or=Math.max(100,O.or+m.od);O.og++;if(m.win===m.me)O.ow++}O.ot=O.og?tierOf(O.or,Math.max(0,Math.min(5,n(op,"ot")))):0;if(!O.og)O.or=0;
 const [jp,jq]=n(a,"jw")-n(b,"jw")>=0?[a,b]:[b,a],jh=new Set(jp.P.map(m=>m.id)),jf=jp.P.length>=100?Math.min(...jp.P.map(m=>m.at)):0;O.jw=n(jp,"jw")+jq.P.filter(m=>okM(m)&&m.jt&&!jh.has(m.id)&&m.at>jf).length;
 const s=n(a,"day")-n(b,"day")''')
r('U:{...u,rs:num(RS),','U:{...u,...O,rs:num(RS),')
r('Object.assign(U,{r:520,g:0,','Object.assign(U,{or:0,og:0,ow:0,ot:0,jw:0,r:520,g:0,')
# --- arkadaş sıralaması
r('const x={a:stat(),n:U.nick||"",f:myIds(),q:myReq()}','const x={a:stat(),n:U.nick||"",f:myIds(),q:myReq(),o:[orN(),U.og||0]}')
r('  if(e){const[i,f]=e,al=','  if(e&&Array.isArray(p.presence.o)&&p.presence.o.every(Number.isFinite)){const v=[Math.max(100,Math.min(3000,Math.round(p.presence.o[0]))),p.presence.o[1]],z=U.frr?.[e[0]];if(z?.[0]!==v[0]||z?.[1]!==v[1]){U.frr={...U.frr,[e[0]]:v};ch=true}}\n  if(e){const[i,f]=e,al=')
r('<div id="flist"></div>','<div id="flist"></div><div id="fsir"></div>')
r(' $("flist").innerHTML=L.map(',' const SR=[[U.nick||"Sen",orN(),U.og||0,1],...L.filter(([i,f])=>!pd(i,f)&&U.frr?.[i]).map(([i,f])=>[frName(i,f),...U.frr[i],0])].sort((a,b)=>!!b[2]-!!a[2]||b[1]-a[1]);$("fsir").innerHTML=SR.length>1?`<h3>Arkadaşlar arası sıralama</h3>${SR.map((x,k)=>`<div class="${x[3]?"ben":""}"><em>${x[2]?k+1:"–"}</em>${bdg(tierOf(x[1]))}<span>${esc(x[0])}</span><b>${x[2]?x[1]:"maç yok"}</b></div>`).join("")}`:"";\n $("flist").innerHTML=L.map(')
# --- profil
r('<div id="mst"></div><h3 class="rth">Süreye göre puanın</h3>','<div id="olg"></div><div id="mst"></div><h3 class="rth">Bota karşı puanların</h3>')
r('$("mst").innerHTML=[[rOf(lastTc()),`${tcN(lastTc())} puanı`],[`${U.w}/${U.g}`,"galibiyet"],[alive,"günlük seri"],[g>=LN*6?"Usta":LIG[g/LN|0][0],"lig"]]','{const p=orN(),t=U.ot||0,nx=OL[t+1],e=$("olg");e.style.setProperty("--c",OL[t][2]);e.innerHTML=`${bdg(t)}<div><small>Online lig</small><b>${OL[t][0]}${U.og?`, ${p} puan`:""}</b><i><i style="width:${nx?Math.max(3,Math.min(100,(p-OL[t][1])/(nx[1]-OL[t][1])*100)):100}%"></i></i><small>${U.og?`${U.og} puanlı maç, ${U.ow||0} galibiyet${nx?`. ${nx[0]} ligi ${nx[1]} puanda`:""}`:"Henüz puanlı online maçın yok"}</small></div>`}$("mst").innerHTML=[[rOf(lastTc()),`${tcN(lastTc())} bot puanı`],[`${U.w}/${U.g}`,"puanlı bot maçı galibiyeti"],[alive,"günlük seri"],[g>=LN*6?"Bitti":LIG[g/LN|0][0],"bulmaca ligi"]]')
# --- bulmaca ligi adları
for a,b in(("Toprak","Çırak"),("Taş","Kalfa"),("Bronz","Usta"),("Gümüş","Uzman"),("Altın","Bilge"),("Elmas","Efsane")):r('["%s","#'%a+{"Toprak":"7a5638","Taş":"6a727a","Bronz":"9c6434","Gümüş":"76858f","Altın":"a47a22","Elmas":"3f7f94"}[a],'["%s","#'%b+{"Toprak":"7a5638","Taş":"6a727a","Bronz":"9c6434","Gümüş":"76858f","Altın":"a47a22","Elmas":"3f7f94"}[a])
r('LIG[l][0]+" ligi"}','"Bulmaca ligi: "+LIG[l][0]}')
open('page.html','w').write(h)
