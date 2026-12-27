h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,b)
# ---- online: yardim yok
r('const hp=(G.mode!=="net"||G.net.cfg.help)&&G.gate===undefined;','const hp=G.mode!=="net"&&G.gate===undefined;')
r('(net?pick("help","Yardımlar: rakibin hamlelerini görme, tehditler, geri alma",[["0","Kapalı"],["1","Açık"]],c.help):"")+','')
r('||net&&c.help==="1"','')
r('help:+c.help,','help:0,');r('help:+!!o.cfg.help}','help:0}')
r('if(G.mode==="net"&&!G.net.cfg.help)return;','if(G.mode==="net")return;')
r('if(o.ep<Q.ep||!Q.cfg.help)return;','return;')
# ---- botta yardim: pencere yerine altta dokunulan uyari
i=h.index('<dialog id="ask">');j=h.index('</dialog>',i)+9
h=h[:i]+'<button id="ast" hidden><i><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2.500 12S6 5.500 12 5.500 21.500 12 21.500 12 18 18.500 12 18.500 2.500 12 2.500 12z"/><circle cx="12" cy="12" r="2.800"/></svg></i><span><b></b><small>Maç puansız olur</small></span><em>Aç</em></button>'+h[j:]
r('function assist(f){','function assist(f,t){')
r('{okf=f;return $("ask").showModal()}f()}','{okf=f;const e=$("ast");e.querySelector("b").textContent=t;e.hidden=false;e.animate?.([{transform:"translateY(24px)",opacity:.3},{transform:"none",opacity:1}],{duration:calm?0:200,easing:"ease-out"});clearTimeout(okT);okT=setTimeout(astOff,6000);return}f()}\nlet okT=0;const astOff=()=>{$("ast").hidden=true;okf=null;clearTimeout(okT)};')
i=h.index('$("askno").onclick=');j=h.index('\n',i);h=h[:i]+'$("ast").onclick=()=>{const f=okf;astOff();if(!G||G.over||!f)return;G.rated=false;save();draw();tip("Yardımlar açıldı, maç puansız");f()};addEventListener("pointerdown",e=>{if(!$("ast").hidden&&!e.target.closest("#ast"))astOff()},true);'+h[j:]
r('G.arrow=null;draw()})}\nfunction hostNet' if 'G.arrow=null;draw()})}\nfunction hostNet' in h else 'function spy(i){assist(()=>{sel=-1;peek=peek===i?-1:i;G.arrow=null;draw()})}','function spy(i){assist(()=>{sel=-1;peek=peek===i?-1:i;G.arrow=null;draw()},"Rakip taşın hamlelerini göster")}')
r('assist(takeBack);','assist(takeBack,"Hamleyi geri al");');r('$("hint").onclick=()=>assist(hint);','$("hint").onclick=()=>assist(hint,"İpucu göster");')
r('$("thr").onclick=()=>assist(()=>{G.thr=!G.thr;save();draw()});','$("thr").onclick=()=>assist(()=>{G.thr=!G.thr;save();draw()},"Tehditleri göster");')
# ---- bitis: sah kazananin rengine gecer ve oyle kalir, dalga butun tahtayi gezer, sonra buyuk yazi
r('q+=`<g data-p="${i}" transform="translate(${x} ${y})" pointer-events="none"><g><g class="mn">${disc(p,k)}','q+=`<g data-p="${i}" transform="translate(${x} ${y})" pointer-events="none"><g><g class="mn">${disc(o.fell===i?-p:p,k)}')
r(' paint($("board"),s,o);$("board").classList.toggle("old"',' if(G.fxT>Date.now()&&!vw&&!rv0&&!a){clearTimeout(fxR);fxR=setTimeout(()=>G&&draw(),G.fxT-Date.now()+30);return}if(G.fell!==undefined&&!vw&&!rv0){o.fell=kingAt(s,G.fell);o.chk=-1}\n paint($("board"),s,o);$("board").classList.toggle("old"')
r('function draw(a){','let fxR=0;function draw(a){')
i=h.index(' vi=-1;const h=G.hist.at(-1);if(why2!=="mat")draw();');j=h.index('\n',i)
h=h[:i]+' vi=-1;if(why2!=="mat")draw();arts(e);finale(w<0?-1:1-w,ttl,`${reason}${x}`,why2==="mat"?650*[1.6,1,.7][U.spd]:350);'+h[j:]
r('e.innerHTML=`<h2 class="${duel()?w<0?"":w===G.me?"win":"loss":""}">${ttl}</h2><p id="ewhy">','e.innerHTML=`<div class="eh">${w<0?"":artc(w?"sb":"sw","ea")}<div><h2 class="${duel()?w<0?"":w===G.me?"win":"loss":""}">${ttl}</h2></div></div><p id="ewhy">')
r('function mateFx(t){','''/* bitiş gösterisi. t: yenilen taraf, berabere ise -1 */
function finale(t,ttl,sub,wait,soft){const g=G,ok=()=>G===g&&g.over&&vi<0&&!inRv()&&!$("game").hidden,sp=[1.6,1,.6][U.spd];let d=wait;if(t>=0){setTimeout(()=>{if(G!==g||!g.over)return;if(ok()){draw();g.fxT=Date.now()+(calm?0:2150*sp);mateFx(t)}g.fell=t;if(calm)draw()},wait);d+=calm?100:2050*sp}if(!ttl)return;
 setTimeout(()=>{if(!ok())return;const e=$("rib"),c=t<0?"":!duel()||soft?"win":t===g.me?"loss":"win";e.className=c;e.innerHTML=`${t<0?"":artc(t?"sw":"sb","ra")}<b>${ttl}</b><small></small>`;e.querySelector("small").textContent=sub.trim();e.hidden=false;arts(e);if(!calm)e.animate([{transform:"translateY(-50%) scaleY(.2)"},{transform:"translateY(-50%) scaleY(1.07)",offset:.65},{transform:"translateY(-50%)"}],{duration:380,easing:"ease-out"});
  if(c==="win")[523,659,784,1047].forEach((f,i)=>tone(f,f,.13,.34,i*.11,"sine"));if(innerWidth<760&&scrollY<60)scrollTo({top:$("top").getBoundingClientRect().top+scrollY-8,behavior:calm?"auto":"smooth"});clearTimeout(ribT);ribT=setTimeout(ribOff,soft?2200:4200)},d)}
let ribT=0;function ribOff(){const e=$("rib");clearTimeout(ribT);if(e.hidden)return;e.hidden=true}
function mateFx(t){''')
r('const ns="http://www.w3.org/2000/svg",R=','const gold="#f0b93a",ns="http://www.w3.org/2000/svg",R=')
r('if(d)q.querySelector(".t").animate([{transform:"none"},{transform:"scale(.86)"},{transform:"none"}],{duration:340*sp,delay:(330+d*75)*sp,easing:"ease-in-out"})})}}','const T=q.querySelector(".t"),f=T.getAttribute("fill"),W={duration:520*sp,delay:(300+d*115)*sp,easing:"ease-in-out"};if(d){q.querySelectorAll("rect").forEach(x=>x.animate([{transform:"none"},{transform:"scale(.7)",offset:.4},{transform:"scale(1.05)",offset:.75},{transform:"none"}],W));T.animate([{fill:f},{fill:gold,offset:.4},{fill:f}],W);el.querySelector(`[data-p="${i}"]>g`)?.animate([{transform:"none"},{transform:"translateY(-11px)",offset:.45},{transform:"translateY(2px)",offset:.8},{transform:"none"}],W)}})}}')
r('id="board" class="b play" role="group" aria-label="Tahta"></svg><div id="pad"></div>','id="board" class="b play" role="group" aria-label="Tahta"></svg><div id="pad"></div><div id="rib" role="status" hidden></div>')
r('function fresh(t){','$("rib").onclick=ribOff;function fresh(t){ribOff();astOff();document.body.classList.remove("done");')
r('function look(k,a){','function look(k,a){ribOff();')
r('G.over=true;G.win=w;G.why=why2;busy=false;','G.over=true;G.win=w;G.why=why2;busy=false;sel=peek=-1;astOff();document.body.classList.add("done");')
# gecmisten acilan bitmis macta da sah rengi
# bulmaca
r('function solved(){const j0=jeton();G.over=true;','function solved(){const j0=jeton();G.over=true;document.body.classList.add("done");finale(1,G.adv?"":"Mat!",G.lig!==undefined||G.day?"Bulmacayı çözdün.":"Soruyu çözdün.",420*[1.6,1,.7][U.spd],true);')
r('</style>\n<nav id="tabs"','''#rib{position:absolute;z-index:5;left:-6px;right:-6px;top:50%;transform:translateY(-50%);display:grid;grid-template-columns:auto 1fr;grid-template-rows:auto auto;align-items:center;gap:0 14px;padding:16px 18px;border-radius:28px;background:linear-gradient(#46687a,#25404e);box-shadow:0 1px 0 #ffffff59 inset,0 22px 44px #000d;color:#fff;cursor:pointer}#rib.win{background:linear-gradient(#5c9447,#315a27)}#rib.loss{background:linear-gradient(#a34d46,#64292b)}#rib b{font:800 min(43px,11.500vw)/1.05 Archivo,sans-serif;font-stretch:108%;text-shadow:0 2px 6px #0007;align-self:end}#rib small{font-size:16px;font-weight:600;line-height:1.3;margin-top:4px;align-self:start}#rib .ra{grid-row:1/3;width:88px;height:88px;border-radius:50%;background:radial-gradient(circle at 40% 28%,#ffe9ad,#d9992a);box-shadow:0 1px 0 #fff9 inset,0 6px 12px #0007}#rib:not(:has(.ra)){grid-template-columns:1fr;text-align:center}
.eh{display:flex;align-items:center;gap:14px}.ea{width:66px;height:66px;border-radius:50%;background:radial-gradient(circle at 40% 28%,#ffe9ad,#d9992a);box-shadow:0 5px 11px #0007}#end .eh h2{font-size:38px;line-height:1.05}#end>h2{font-size:38px!important}#end p{font-size:16.5px}.done #game:not(.rv) #end{order:-1}.done #game #cyc{display:none}
#ast{position:fixed;z-index:8;left:max(12px,50vw - 230px);right:max(12px,50vw - 230px);bottom:calc(12px + env(safe-area-inset-bottom,0px));display:flex;align-items:center;gap:13px;text-align:left;padding:12px 14px;min-height:68px;border-radius:26px;background:linear-gradient(#fffaf0,#e6d9bd)!important;color:#1b1c1f;box-shadow:0 1px 0 #fff inset,0 14px 30px #000c}#ast i{flex:none;display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:#1b1c1f1a}#ast svg{width:25px;fill:none;stroke:currentColor;stroke-width:2;stroke-linejoin:round}#ast span{flex:1}#ast b,#ast small{display:block}#ast b{font-size:16.5px;line-height:1.2}#ast small{font-size:14.5px;font-weight:500;margin-top:2px;color:#55503f}#ast em{font-style:normal;font-weight:800;padding:10px 17px;border-radius:20px;background:linear-gradient(#ffdc86,#e9a828);box-shadow:0 1px 0 #fff9 inset,0 3px 7px #0005}
</style>\n<nav id="tabs"''')
r('function amend(w,y){G.win=w;G.why=y;','function amend(w,y){G.win=w;G.why=y;G.fell=w<0?undefined:1-w;ribOff();draw();')
open('page.html','w').write(h)
