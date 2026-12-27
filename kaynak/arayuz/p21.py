import re
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,b)
I=lambda d,x='':f'<i><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/>{x}</svg></i>'
# hamle satiri ustte, ileri geri ve yardimlar tahtanin altinda tek serit
r('<div id="wrap"><div class="row" id="top">','<div id="wrap"><div id="lgb"><div id="log"></div></div><div class="row" id="top">')
i=h.index('<div id="nav"><button data-n="0"');j=h.index('<div id="rvw" hidden>');h=h[:i]+'<div id="dock"><div id="nav"><button data-n="-" aria-label="Bir hamle geriye bak">'+I('M15 5l-7 7 7 7')+'<span>Geri</span></button><button data-n="+" aria-label="Bir hamle ileriye bak">'+I('M9 5l7 7-7 7')+'<span>İleri</span></button></div><div id="ctl"><button id="undo">'+I('M9 14L4 9l5-5M4 9h9.500a6 6 0 0 1 0 12H9')+'<span>Geri al</span></button><button id="hint">'+I('M9.500 18h5M10.500 21h3M12 3a6 6 0 0 0-3.700 10.700c.8.700 1.200 1.400 1.200 2.300h5c0-.9.4-1.600 1.200-2.300A6 6 0 0 0 12 3z')+'<span>İpucu</span></button><button id="thr" aria-pressed="false">'+I('M12 2.500v4M12 17.500v4M2.500 12h4M17.500 12h4','<circle cx="12" cy="12" r="6"/>')+'<span>Tehdit</span></button><button id="quit">'+I('M6 21V4M6 5c4-2.500 7 2 12 0v9c-5 2-8-2.500-12 0')+'<span>Bitir</span></button></div></div>\n<div id="drw" role="alertdialog" aria-label="Beraberlik teklifi" hidden><b>Rakibin beraberlik teklif ediyor</b><button id="drn">Reddet</button><button id="dry" class="main">Kabul et</button></div>\n'+h[j:]
r('<div id="ctl"><button id="undo">Geri al</button><button id="hint">İpucu</button><button id="thr" aria-pressed="false">Tehditler</button><button id="quit">Pes et</button></div>','')
r('$("thr").textContent=G.thr?"Tehditler açık":"Tehditler";$("quit").textContent=sure?"Emin misin?":"Pes et";','')
r('b.disabled=k==="0"||k==="-"?!V&&n===0:V&&k==="+"?true:k==="+"?!vw:!len});','b.disabled=k==="-"?!V&&n===0:V?true:!vw;b.classList.toggle("glow",k==="+"&&vw&&!rv0)});if($("log").parentNode!==$(rv0?"nav":"lgb"))$(rv0?"nav":"lgb").append($("log"));$("lgb").hidden=les||rv0;$("dock").hidden=les;')
r('$("nav").onclick=e=>{const b=e.target.closest("button");if(!b)return;if(b.dataset.v)','$("lgb").onclick=$("nav").onclick=e=>{const b=e.target.closest("button");if(!b)return;if(b.dataset.v)')
r('if(k==="0")look(0);if(k==="-")','if(k==="-")')
i=h.index('if(k==="r"){const h=G.hist.at(-1);say=""');j=h.index('}};',i);h=h[:i]+h[j+1:]
# oyuncu satiri: resim, ad, puan
r('const line=t=>`<b class="${(!G.over||rv0)&&s.t===t?"on":""}">${esc(who(t))}${G.mode==="ai"&&t===G.me&&G.rated?`, ${U.r}`:G.mode==="ai"&&t!==G.me?`, ${ELO[G.lv]}`:""}${G.mode==="net"&&t!==G.me&&!G.net.on?" (bağlı değil)":""}</b>','const line=t=>`<canvas class="art av ${t?"bl":"wh"}" data-art="${G.mode==="ai"&&t!==G.me?"bot":t?"sb":"sw"}" aria-hidden="true"></canvas><b class="${(!G.over||rv0)&&s.t===t?"on":""}">${esc(who(t))}<small>${G.mode==="ai"&&t===G.me&&G.rated?`${U.r} puan`:G.mode==="ai"&&t!==G.me?`${ELO[G.lv]} puan`:G.mode==="net"&&t!==G.me&&!G.net.on?"bağlı değil":G.mode==="two"&&!G.names?"":t?"Siyah":"Beyaz"}</small></b>')
r('$("bot").innerHTML=line(lo)}','$("bot").innerHTML=line(lo);if(!rv0)arts($("wrap"))}for(const[e,t]of[["top",1-lo],["bot",lo]])$(e).classList.toggle("me",!G.over&&!vw&&s.t===t);')
# bitirme penceresi
r('<dialog id="lgd"','<dialog id="endd"><h2>Maçı bitir</h2><p class="note" id="edn"></p><button id="edraw">'+I('M4 9h16M4 15h16')+'<span><b></b><small></small></span></button><button id="eres">'+I('M6 21V4M6 5c4-2.500 7 2 12 0v9c-5 2-8-2.500-12 0')+'<span><b>Pes et</b><small></small></span></button><button id="eback" class="main">Maça devam et</button></dialog>\n<dialog id="lgd"')
r('$("quit").onclick=()=>{if(!sure){sure=true;return draw()}run++;over(duel()?1-G.me:1-G.s.t,"pes")};','''/* maçı bitirme: pes ve beraberlik tek yerde, yanlışlıkla basılmasın */
const DGAP=10,canDraw=()=>G&&!G.over&&KEEPS()&&G.gate===undefined;
$("quit").onclick=()=>{if(!G||G.over)return;const two=G.mode==="two",D=$("edraw"),w=!two&&G.hist.length<2?"İlk hamlelerden sonra teklif edebilirsin.":!two&&G.dl!==undefined&&G.hist.length-G.dl<DGAP?`${Math.ceil((DGAP-G.hist.length+G.dl)/2)} hamle sonra yeniden teklif edebilirsin.`:G.mode==="ai"&&!human()?"Sıra sana gelince teklif edebilirsin.":"";D.hidden=!canDraw();D.disabled=!!w;D.querySelector("b").textContent=two?"Berabere bitir":"Beraberlik teklif et";D.querySelector("small").textContent=w||(two?"İki oyuncu da kabul ediyorsa bas.":"Rakip kabul ederse maç berabere biter.");$("eres").querySelector("small").textContent=two?`${G.s.t?"Siyah":"Beyaz"} kaybeder.`:"Maçı kaybedersin.";$("edn").textContent=G.gate!==undefined?"Terfi için kazanman gerekiyor, bu maçta beraberlik yok.":"";$("edn").hidden=G.gate===undefined;$("endd").showModal()};
$("eback").onclick=()=>$("endd").close();$("endd").addEventListener("click",e=>{if(e.target===$("endd"))$("endd").close()});
$("eres").onclick=()=>{$("endd").close();if(!G||G.over)return;run++;over(duel()?1-G.me:1-G.s.t,"pes")};
$("edraw").onclick=()=>{$("endd").close();if(!canDraw())return;if(G.mode==="two"){run++;return over(-1,"anlaşma")}G.dl=G.hist.length;if(G.mode==="net"){G.net.dr=G.hist.length;tip("Beraberlik teklifin gönderildi");save();return pub()}
 /* bilgisayar: maç uzadıysa ve kendi durumu daha iyi değilse kabul eder */
 if(!human())return;const g=G,v=new Brain().go(G.s,3,500)[0]?.v??0,ok=G.hist.length>=40&&v>=-25||v>=150;tip("Rakip düşünüyor");setTimeout(()=>{if(G!==g||G.over)return;if(ok){run++;over(-1,"anlaşma")}else tip("Rakip beraberliği kabul etmedi")},900)};
/* online teklif: rakibin hamle sayısıyla gelir; hamle yapınca ya da Reddet'e basınca düşer */
const drOn=()=>{const g=ng();return!!g&&!g.over&&g.net.od>=0&&g.net.od!==g.net.dx&&g.net.od>=g.hist.length-1};
function drLook(o){const g=ng();if(!g||g.over){$("drw").hidden=true;return}const n=g.net,L=g.hist.length;if(o){if(n.dr>=0&&o.dx===n.dr){n.dr=-1;tip("Rakibin beraberliği kabul etmedi")}const d=Number.isInteger(o.dr)&&o.dr>1&&o.dr<=L+1?o.dr:-1;if(d!==n.od){n.od=d;if(drOn())tone(520,660,.12,.25,0,"sine")}}
 if(n.od>=0&&n.od!==n.dx&&L>n.od&&g.hist[L-1].s.t===g.me)n.dx=n.od;$("drw").hidden=!drOn()}
$("dry").onclick=()=>{if(!drOn())return drLook();run++;over(-1,"anlaşma")};$("drn").onclick=()=>{const g=ng();if(!g)return;g.net.dx=g.net.od;drLook();save();pub()};''')
r('$("nb").hidden=true;let ttl,x="";','$("nb").hidden=$("drw").hidden=true;if($("endd").open)$("endd").close();let ttl,x="";')
r('pes:"Pes edildi.",','pes:"Pes edildi.",anlaşma:"Anlaşarak berabere bitti.",')
r('const CLAIM=["pes","süre","kopma","ilk","bağ"]','const CLAIM=["pes","süre","kopma","ilk","bağ","anlaşma"]')
r('function pub(){if(!rm||!Q)return;const g=ng();rm.presence({g:{','function pub(){if(!rm||!Q)return;const g=ng();if(g)drLook();rm.presence({g:{dr:g?.net.dr??-1,dx:g?.net.dx??-1,')
r('(R[1]==="bağ")!==(R[0]<0))return;const[w,y]=R,me=G.me,mo=offNow(G);','(R[1]==="bağ"||R[1]==="anlaşma")!==(R[0]<0))return;const[w,y]=R,me=G.me,mo=offNow(G);if(y==="anlaşma"){if(!G.over&&G.net.dr>=0&&G.net.dr>=G.hist.length-2)over(-1,y);return}')
r('{slow:k===log.length-1})}pub()} if(!G.over)settle(o)}','{slow:k===log.length-1})}pub()} if(!G.over)settle(o);if(!G.over)drLook(o)}')
r('function fresh(t){','function fresh(t){$("drw").hidden=true;')
r('$("ctl").hidden=true;$("say").hidden=true;tone(','$("ctl").hidden=true;$("say").hidden=true;document.body.classList.toggle("over",true);tone(') if False else None
r('function show(id){clean();','function show(id){clean();document.body.classList.toggle("play",id==="game");')
r('window.ZG={','ART.sw=(c,w,h)=>pawn(c,w/2,h*.86,w*.62,2);ART.sb=(c,w,h)=>pawn(c,w/2,h*.86,w*.62,-2);ART.bot=ART.ai;\nwindow.ZG={')
r('</style>\n<nav id="tabs"',open('stil5.css').read()+'</style>\n<nav id="tabs"')
open('page.html','w').write(h)
