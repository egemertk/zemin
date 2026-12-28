# kıvrık köşe işareti, jeton kuralları, nerede kaçırdım, rakip yoksa bot, kendi maçından bulmaca, büyük yazı
import re
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:110]);h=h.replace(a,b)
r('/* karar turu */','''/* karar turu */
#nxq,#lbot{display:grid;grid-template-columns:1fr 1fr;gap:10px 20px;padding:15px;border-radius:22px;background:#0c0e1366}#nxq b,#nxq small,#lbot b.t,#lbot p{grid-column:1/-1;text-align:center;margin:0}#nxq b,#lbot b.t{font-size:17px}#nxq small,#lbot p{font-size:14.5px;line-height:1.4;color:#d0d9dd}#nxq button,#lbot button{min-height:50px!important;border-radius:22px!important;font-size:16px!important;font-weight:750}#lbot[hidden]{display:none}#lbot{justify-self:stretch;background:#20262f}#lbot .main{background:linear-gradient(#ffdc86,#e9a828);color:#2a1b02}
#fcode{white-space:nowrap}
/* büyük yazı: yazılar ve düğmeler büyür, maç tahtası aynı kalır */
.big main>section:not(#game):not(#edit),.big dialog,.big #tabs{zoom:1.16}.big #fcode{font-size:21px;letter-spacing:.02em}.big #mst{grid-template-columns:1fr 1fr}.big #rts{grid-template-columns:1fr 1fr!important}.big #game .row b{font-size:19px!important}.big #game .row b small{font-size:16px!important;color:#dbe5ea!important}.big #game #dock button{font-size:16px!important}.big #ubt{font-size:17px}.big #game #ttl{font-size:21px!important}.big #game:not(.rv) #cyc{font-size:16.5px!important}.big #game #log button{font-size:17px!important}.big #game #end p{font-size:19px!important}.big #game #end .btn button{font-size:17px!important}.big #nb{font-size:17px}.big #note p{font-size:18.5px!important}.big .okl{font-size:16px}.big #say{font-size:19px}.big #tip,.big #ast b{font-size:18px}.big #ast small{font-size:16px}.big #mor button{font-size:16px}
@media(max-width:759px){.big #hero{height:min(400px,46svh)!important;min-height:250px!important}}@media(max-width:759px) and (max-height:770px){.big #hero p{display:none}}@media(min-width:900px){.done #game:not(.rv):has(.ms) #mvl{height:clamp(100px,calc(100svh - 566px),430px)}}@media(max-width:380px){.big #home #cards b{font-size:21px}.big #game .hand{padding-inline:5px 9px}}''')
# --- işaret: yalnız dokunulan taşın kendi karesinde kıvrık köşe
r('nxs:U.nx===undefined&&!G.adv,nx:nxOn()||!!G.adv&&!G.quiz,','fold:nxOn()&&!G.quiz&&s.p[sel>=0&&sel<63?sel:peek>=0?peek:99]?sel>=0&&sel<63?sel:peek:-1,')
r('${(o.arrows||[]).map(arrow).join("")}${ov}</g>','${(o.arrows||[]).map(arrow).join("")}${ov}${o.fold>=0?foldSvg(at(o.fold),(s.s[o.fold]+1)%3):""}</g>')
r('function paint(el,s,o={}){','const foldSvg=([x,y],k)=>`<g class="fold" pointer-events="none" transform="translate(${x} ${y})"><path d="M29.300 1V25.300a4 4 0 0 1-4 4H1z" fill="${COL[k]}" stroke="#0006"/><g transform="translate(19.500 19.500)">${glyph(k,"#fff",5.600,.4)}</g><path d="M29.300 1L1 29.300C5 23 5.500 17 6 7C16 6.500 23 5 29.300 1z" fill="#efe6d2" stroke="#0006" stroke-width=".8"/></g>`;function paint(el,s,o={}){')
r('const nxOn=()=>U.nx!==undefined?!!U.nx:(U.g||0)+(U.og||0)<5&&KEEP.includes(G?.mode||"ai");','const nxOn=()=>G?.mode==="lesson"||!!G?.adv||(U.nx!==undefined?!!U.nx:!!U.nq||(U.mc??(U.g||0)+(U.og||0))<5);')
r('pick("nx","Karenin sıradaki işareti",[[1,"Göster"],[0,"Gizle"]]','pick("nx","Taşa dokununca karenin sıradaki hali",[[1,"Göster"],[0,"Gizle"]]')
r('function over(w,why2){if(G.over)return;','function over(w,why2){if(G.over)return;let nxA=0;if(why2!=="iptal"){if(U.mc===undefined)U.mc=(U.g||0)+(U.og||0);const z=U.nx===undefined&&nxOn();U.mc++;if(z)U.nq=1;nxA=z&&U.mc>=5}')
r('if(jw){const g=G;setTimeout','if(nxA)$("ewhy").insertAdjacentHTML("afterend",\'<div id="nxq"><b>Köşedeki işaret kalsın mı?</b><small>Taşa dokununca, kalktığında karenin neye dönüşeceğini gösterir. Sonra Ayarlardan değiştirebilirsin.</small><button data-e="nx0">Kapat</button><button data-e="nx1" class="main">Kalsın</button></div>\');if(jw){const g=G;setTimeout')
# --- jeton
i=h.index('let SKT="",HT="";function onCoin(w,y){');j=h.index('/* sonuç sonradan değişirse',i)
h=h[:i]+'''let SKT="",HT="";const jtD=f=>PAST.some(m=>m.jt&&f(m)&&Math.floor((m.at-new Date().getTimezoneOffset()*6e4)/864e5)===day());
/* bot: günde bir kez, puanına yakın botu ilk mat edişte 5. Online: yalnız rastgele rakipte, aynı rakipten günde bir kez; seri de yalnız orada. Arkadaş maçı jeton vermez */
function onCoin(w,y){SKT=HT="";if(G.gate!==undefined)return 0;let n=0;if(G.mode==="ai"){if(w!==G.me||y!=="mat"||!G.rated||!G.rnd||jtD(m=>m.mode==="ai"))return 0;if(ELO[G.lv]<rOf(G.tc?.k||"0")-150-Math.max(0,G.dr||0)){SKT=" Bu seviye sana kolay, günün 5 jetonu puanına yakın botta.";return 0}n=5;HT=" Günün ilk bot matı!"}
 else{const c=G.net.cfg||{};if(!c.rq||!c.rt||G.hist.length<2)return 0;if(w!==G.me){U.sk=0;return 0}if(y!=="mat"&&G.hist.length<10||jtD(m=>m.of===G.net.fid)||U.sd?.[G.net.fid]===day())return 0;U.sd={[G.net.fid]:day(),...Object.fromEntries(Object.entries(U.sd||{}).filter(([,d])=>d===day()))};
 if(y==="mat"&&jDay()<10){n=Math.ceil(G.hist.length/2)<=10?2:1;if(n===2)HT=` ${Math.ceil(G.hist.length/2)} hamlede bitirdin, hızlı mat ödülü 2 jeton!`}
 U.sk=(U.sk||0)+1;const D=U.skd?.d===day()?{...U.skd}:{d:day()};if(U.sk===3&&!D.a){D.a=1;n+=5;SKT=" Art arda 3 galibiyet, +5 jeton!"}else if(U.sk===5&&!D.b){D.b=1;n+=10;SKT=" Art arda 5 galibiyet, +10 jeton!"}else if(U.sk<3&&!D.a)SKT=` Seri ${U.sk}/3.`;else if(U.sk<5&&!D.b)SKT=` Seri ${U.sk}/5.`;U.skd=D;if(U.sk>=5)U.sk=0}
 if(n){U.jw=(U.jw||0)+n;G.jt=n}return n}
'''+h[j:]
r('help:0,side:+(Math.random()<.5)},c,"Rakip bulundu, maç başlıyor.",bg)','help:0,rq:1,side:+(Math.random()<.5)},c,"Rakip bulundu, maç başlıyor.",bg)')
r('lm:+!!o.cfg.lm};','lm:+!!o.cfg.lm,rq:+!!o.cfg.rq};')
# --- rakip yoksa bot
r('<div id="lchp"></div>','<div id="lchp"></div><div id="lbot" hidden><b class="t">Şu an boşta rakip yok</b><p>İstersen puanına yakın bir <b>botla</b> oyna. Online puanın değişmez.</p><button id="lbno">Beklemeye devam</button><button id="lbyes" class="main">Botla oyna</button></div>')
r('function lobby(t,x,c,bg){','function lobby(t,x,c,bg){$("lbot").hidden=true;')
r('const stop=()=>{end=true;','let bo=false;const stop=()=>{$("lbot").hidden=true;end=true;')
r('if(id!==nrun)return clearInterval(iv);const bg=$("lobby").hidden;','if(id!==nrun)return clearInterval(iv);if(!bo&&Date.now()-q0>1e4&&!$("lobby").hidden&&!document.hidden){bo=true;$("lbot").hidden=false;tone(520,660,.08,.2,0,"sine")}const bg=$("lobby").hidden;')
r('$("quick").onclick=()=>quick();','$("quick").onclick=()=>quick();$("lbno").onclick=()=>$("lbot").hidden=true;$("lbyes").onclick=()=>{const c=U.cfg,tc=qtc(),size=+c.qs||6;closeNet();U.cfg={...c,opp:"ai",lv:"a",tc,size,map:"r",side:"r",kind:"p"};begin();U.cfg=c};')
# --- nerede kaçırdım
r('if(!hakOk())return;if(G.rv)return openRev();auw++;','if(!rvCb&&!hakOk())return;if(G.rv)return rvEnd();auw++;')
r('if(!g.rv)rFin();if($("rvd").open)$("rvd").close();openRev()}','if(!g.rv)rFin();if($("rvd").open)$("rvd").close();rvEnd()}')
r('let rJob=0;function rStop(){','let rvCb=null;const rvEnd=()=>{const f=rvCb;rvCb=null;f?f():openRev()};let rJob=0;function rStop(){rvCb=null;')
r('Maçı incele${hakT()}</button>','Maçı incele${hakT()}</button>${duel()&&!ip&&w>=0&&w!==G.me&&G.hist.length>5?\'<button data-e="miss" class="ms">Nerede kaçırdım?</button>\':""}')
r('#nxq,#lbot{','#end .btn .ms{grid-column:1/-1;min-height:48px;background:linear-gradient(#5b8fb0,#33617f)!important;font-weight:750}#nxq,#lbot{')
r('async function puzzleMove(m,o){if(G.acc)','''/* kendi maçından konum: k = good (kendi matın), miss (kaçan mat), err ya da lost (daha iyisi vardı) */
const wpD=(L,m)=>wp(L[0][1])-wp(vOf(L,m));
function missGo(){rvCb=()=>{const g=G,R=g.rv;let b=-1,bd=7;g.hist.forEach((h,i)=>{if(h.s.t!==g.me)return;const d=wpD(R.L[i],h.m);if(d>bd){bd=d;b=i}});if(b<0){R.on=false;return tip("Belirgin bir hata yok, rakibin iyi oynadı")}const h=g.hist[b];ownErr({id:g.id,n:b,k:"lost",L:R.L[b],back:()=>openGame(g.id)},h.s,h.m)};review()}
function ownErr(own,s,m){const L=own.L,a=Math.round(wp(L[0][1])),b=Math.round(wp(vOf(L,m)));own.m=m;run++;puz0({k:0,own,me:s.t,s:cloneS(s),n:1,sol:[L[0][0]],text:`<b>${short({s,m})} oynamıştın.</b> Kazanma şansın %${a} iken %${b} oldu. Daha iyi hamleyi bul.`},own.k==="lost"?"Nerede kaçırdım?":"Senin maçından")}
async function ownMove(m,o){const w=G.own,id=run,no=t=>{sel=-1;busy=false;G.wrong=(G.wrong||0)+1;say=`${t}<br>${G.text}`;tone(180,120,.2,.2);draw()};if(m===w.m)return no("Maçta bunu oynamıştın.");let v=w.L.find(x=>x[0]===m)?.[1];if(v===undefined){busy=true;sel=-1;say="Hamlene bakılıyor.";draw();const L=await ask("review",G.s,{ms:450,m,nx:null});if(id!==run)return;busy=false;v=L?.find(x=>x[0]===m)?.[1]??-1e9}
 const b=wp(w.L[0][1]),d=b-wp(v);if(m!==w.L[0][0]&&d>Math.max(5,wpD(w.L,w.m)*.35))return no(d<wpD(w.L,w.m)?"Maçtakinden iyi, ama daha güçlüsü var. Tekrar dene.":"Bu da çözmüyor. Tekrar dene.");const s0=doMove(m);tock(s0.p[m&63],.15);G.over=true;draw({m,s0,...o});tone(392,587,.14,.5,.3,"sine");setTimeout(()=>id===run&&ownDone(),420)}
function ownDone(){const w=G.own,e=$("end");document.body.classList.add("done");G.over=true;$("say").hidden=$("ctl").hidden=true;say="";U.oq=[...(U.oq||[]),w.id+":"+w.n].slice(-200);if(w.day){U.op={...U.op,done:1};U.oc=(U.oc||0)+1}save();
 const t=G.helped?["Böyleydi","Çözümü gördün. Bir dahakine sen bulursun."]:w.k==="good"?["Yine buldun","Bu matı maçta da böyle bulmuştun."]:w.k==="miss"?["Bu sefer kaçmadı","Maçta bu matı görmemiştin."]:["Buldun",w.k==="lost"?"Maçı burada kaçırmıştın.":"Maçtaki hamlenden daha iyisi buydu."];e.hidden=false;e.innerHTML=`<h2>${t[0]}</h2><p>${t[1]}</p><div class="btn"><button class="main" data-e="ownsee">O maçta ne yaptığını gör</button><button data-e="ownb">${w.k==="lost"?"Maça dön":"Bulmacalara dön"}</button></div>`;endSee()}
/* günde en çok bir soru: 3 sorudan 1'i senin kendi matın, kalanı kaçan mat ya da hata. Aynı an iki kez sorulmaz, maçın üstünden 3 gün geçmiş olmalı */
const OWD=()=>SAT?0:3,ownR=()=>U.op?.d===day()&&!U.op.done&&PAST.some(m=>m.id===U.op.id);let owB=false;
async function ownPick(){if(U.op?.d===day()||owB)return;owB=true;try{const good=(U.oc||0)%3===0,Q=new Set(U.oq||[]),A=PAST.filter(m=>(m.mode==="ai"||m.mode==="net")&&m.log.length>5&&m.at<Date.now()-OWD()*864e5&&!m.shared).slice(0,30),F={};
 for(const m of A){const s=decP(m.start);if(!s)continue;const H=[];for(const x of m.log){if(!legal(s).includes(x))break;H.push({s:cloneS(s),m:x});make(s,x)}const M=H.map((h,i)=>i).filter(i=>H[i].s.t===m.me&&!Q.has(m.id+":"+i));if(!M.length)continue;const put=(k,n,mt,sol)=>F[k]??={d:day(),id:m.id,n,k,mt,sol};
  if(m.win===m.me&&m.why==="mat"&&!F.good){const l=H.length-1,p=l-2;if(p>=0&&M.includes(p)){const S=await ask("mate",H[p].s,{n:2});if(S.includes(H[p].m)&&!mateIn(H[p].s,1).length)put("good",p,2,S)}if(!F.good&&M.includes(l))put("good",l,1,mateIn(H[l].s,1,true))}
  if(!F.miss)for(const i of M.slice(-8)){if(mateIn(H[i].s,1).length){const S=mateIn(H[i].s,1,true);if(!S.includes(H[i].m)){put("miss",i,1,S);break}continue}const S=await ask("mate",H[i].s,{n:2});if(S.length&&!S.includes(H[i].m)){put("miss",i,2,S);break}}
  if(!F.err&&m.rv&&rOpen(m.rv,H)){let b=-1,bd=12;for(const i of M){const d=wpD(H[i].L,H[i].m);if(d>bd){bd=d;b=i}}if(b>=0)put("err",b,0,null)}
  if($("puz").hidden)return;if(good?F.good:F.miss||F.err)break}
 const p=good?F.good||F.miss||F.err:F.miss||F.err||F.good;if(p){U.op=p;save();ownCard()}}finally{owB=false}}
function ownCard(){const e=$("ownc");if(!e)return;const o=U.op;e.innerHTML=ownR()?`<button data-c="own" class="flat">${artc("sw")}<span><b>Senin maçından</b><small>${o.k==="good"?"Bu matı bir kez bulmuştun, yine bulabilir misin?":o.k==="miss"?`${o.mt===1?"Tek":o.mt} hamlede mat vardı, kaçırmıştın`:"Burada daha iyi bir hamlen vardı"}</small></span></button>`:"";arts(e)}
function ownPlay(back){const o=U.op,m=PAST.find(x=>x.id===o.id),s=m&&decP(m.start);if(!s)return;const H=[];for(const x of m.log){H.push({s:cloneS(s),m:x});make(s,x)}const h=H[o.n],own={id:o.id,n:o.n,k:o.k,day:1,back:back||(()=>{LT="puz";leave()})};if(o.k==="err"){if(!rOpen(m.rv,H))return;own.L=h.L;return ownErr(own,h.s,h.m)}
 run++;puz0({k:0,own,me:h.s.t,s:cloneS(h.s),n:o.mt,sol:o.sol,text:`<b>${o.mt===1?"Tek hamlede":o.mt+" hamlede"} mat.</b> ${o.k==="good"?`${foe(m)} karşısında bu matı bulmuştun, yine bulabilir misin?`:`${foe(m)} karşısında bu fırsat vardı, bu kez bul.`}`},"Senin maçından")}
async function puzzleMove(m,o){if(G.own?.L)return ownMove(m,o);if(G.acc)''')
r('function solved(){','function solved(){if(G.own){G.over=true;finale(1-G.me,"","",true);tone(392,587,.14,.5,.4,"sine");const g=G;return void setTimeout(()=>G===g&&ownDone(),700)}')
r('$("end").onclick=e=>{const k=e.target.closest("[data-e]")?.dataset.e;','$("end").onclick=e=>{const k=e.target.closest("[data-e]")?.dataset.e;if(k==="nx0"||k==="nx1"){U.nx=k==="nx1";save();$("nxq")?.remove();return tip(U.nx?"İşaret açık kalacak":"İşaret kapandı, Ayarlardan açabilirsin")}if(k==="miss")return missGo();if(k==="ownsee"){const o=G.own;openGame(o.id);return watch(o.n)}if(k==="ownb")return G.own.back();if((k==="next"||k==="lignext")&&ownR()){const L=G.lig;return ownPlay(k==="next"?()=>puzzle(U.pz):()=>{ligUp=-1;step1(L+1)})}')
r('async function watch(){const g=G,id=++auw;look(0);','async function watch(z=0){const g=G,id=++auw;look(z);')
r('flip=()=>duel()&&G.me===1','flip=()=>(duel()||!!G.own)&&G.me===1')
r('const who=t=>','const who=t=>G.own?t===G.me?"Sen":"Rakip":')
r('siyahın bir çıkışı var. Tekrar','${G.own?"rakibin":"siyahın"} bir çıkışı var. Tekrar')
r('say="Doğru. Siyah cevap veriyor."','say=G.own?"Doğru. Rakibin cevap veriyor.":"Doğru. Siyah cevap veriyor."')
r('if(G.mode==="puzzle"){const m=G.sol[0];','if(G.own){const m=G.sol[0];G.helped=true;sel=-1;G.arrow=[[m>>6,m&63,GRN,G.me]];say="İyi hamle buydu, sen oyna.";return draw()}if(G.mode==="puzzle"){const m=G.sol[0];')
r('$("hint").disabled=!human();','$("hint").disabled=!human();$("hint").querySelector("span").textContent=G.own?"Göster":"İpucu";')
r('ligCard()+daily()+`<button data-c="fre"','ligCard()+daily()+`<div id="ownc" style="display:grid"></div><button data-c="fre"')
r(' arts($("puz"));dayArt($("puz"));',' ownCard();ownPick();arts($("puz"));dayArt($("puz"));')
r('if(k==="fre")puzzle(U.pz);','if(k==="fre")puzzle(U.pz);if(k==="own")ownPlay();')
# --- büyük yazı
r('$("sets").innerHTML=`','document.body.classList.toggle("big",!!U.big);$("sets").innerHTML=`')
r('+pick("snd","Ses"','+pick("big","Yazı boyutu",[[0,"Normal"],[1,"Büyük"]],+!!U.big)+pick("snd","Ses"')
r('nzR(U);dress();','nzR(U);document.body.classList.toggle("big",!!U.big);dress();')
# --- lig çubuğu maç yokken boş
r('width:${nx?Math.max(3,','width:${!U.og?0:nx?Math.max(3,')
open('page.html','w').write(h)
