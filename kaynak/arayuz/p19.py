import re
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,b)
def fn(start,new=''):
    global h
    assert h.count(start)==1,(h.count(start),start); i=h.index(start);j=h.index('\n',i);h=h[:i]+new+h[j+1:]
# eski cizimler gider
fn('function ligCard(){');fn('const emblem=l=>')
i=h.index('function puz(){');j=h.index('\n',h.index('$("road").onclick=',i));h=h[:i]+h[j+1:]
i=h.index('function learn(){const row=');j=h.index('$("lbas").onclick=$("ladv").onclick=',i);k=h.index('\n',j);h=h[:i]+h[k+1:]
odul=open('odul.js').read();iso=open('iso.js').read().replace('const C=typeof k==="number"?COL[k]:k','@@').replace('C=typeof k==="number"?COL[k]:k','C=typeof k==="number"?ICOL[k]:k')
i=h.index('/* ---- arkadaşlar: herkesin');h=h[:i]+odul.replace('/* ---- lig haritası ---- */',iso+'/* ---- lig haritası ---- */')+h[i:]
# ana ekran
r('<svg id="demo" class="b" aria-hidden="true"></svg><div id="tb">','<canvas id="demo" aria-hidden="true"></canvas><canvas id="demo3" aria-hidden="true"></canvas><div id="tb">')
r('</button></div><div id="ht">','</button><button class="jet"></button></div><div id="ht">')
r('<section id="puz" class="view" hidden><div class="head"><h2>Bulmaca</h2></div>','<section id="puz" class="view" hidden><div class="head"><h2>Bulmaca</h2><button class="jet"></button></div>')
r('<h2>Öğren</h2></div><h3>Temel</h3>','<h2>Öğren</h2><b id="lpr"></b></div><div id="lnx"></div><h3>Temel</h3>')
r('<div id="mst"></div>','<div id="mst"></div><button id="shp" class="flat jshop"><canvas data-art="ed" class="art" aria-hidden="true"></canvas><span><b>Zemin ve taş takımları</b><small>Bulmacalardan kazandığın jetonlarla aç</small></span></button>')
r('<dialog id="rvd"','<dialog id="lgd" aria-label="Lig yolu"></dialog>\n<dialog id="shop"><div class="inl" style="align-items:center"><h2 style="flex:1;margin:0">Görünüm</h2><button class="jet" tabindex="-1"></button></div><div id="shb"></div><button id="shx">Kapat</button></dialog>\n<dialog id="rvd"')
i=h.index(' const cd=([k,t,x],big)=>');j=h.index('const cu=U.cur;$("rsub")',i)
h=h[:i]+''' const cd=(k,t,x,c)=>`<button data-c="${k}" class="${c}">${artc(k,"full")}<span><b>${t}</b><small>${x}</small></span></button>`;$("cards").innerHTML=(U.les?"":`<button data-c="les" class="first"><svg class="b" data-mini="b-1" aria-hidden="true"></svg><span><b>Oyunu öğren</b><small>Dört kısa ders, sonra ilk maçın</small></span></button>`)+cd("net","Online","Canlı rakip bul","big k0")+cd("ai","Bota karşı",U.les?`Puanın ${U.r}`:"Yedi seviye","big k1")+daily()+ligCard()+cd("two","Yan yana","Aynı telefonda iki kişi","half k2")+cd("ed","Serbest tahta","Kendi konumunu kur","half k3");arts($("home"));dayArt($("home"));minis($("cards"));coins();'''+h[j:]
fn('function demo(){stopDemo();','const demo=heroStart;\n')
r('function stopDemo(){clearTimeout(dt);dt=0;','function stopDemo(){heroStop();clearTimeout(dt);dt=0;')
# renk dongusu yaninda gosterge
i=h.index('$("cyc").innerHTML=');j=h.index('\n',i);h=h[:i]+'function cyc(){'+h[i:j]+'}cyc();'+h[j:]
# oduller
r('if(U.day!==day()){U.st=U.day===day()-1?U.st+1:1;U.day=day()}}','if(U.day!==day()){U.st=U.day===day()-1?U.st+1:1;U.day=day();U.dc=(U.dc||0)+dPay(U.st)}}')
r('function solved(){G.over=true;','function solved(){const j0=jeton();G.over=true;')
r('if(G.adv)return endAdv(...G.adv,how);e.hidden=false;','const jw=jeton()-j0;if(G.adv){endAdv(...G.adv,how,jw);return pay(jw,e)}e.hidden=false;')
r('function endAdv(c,i,x){','function endAdv(c,i,x,jw=0){')
r('</p>`:x?`<h2>Mat</h2><p>${x}</p>`:""}<div class="btn">','</p>`:x?`<h2>Mat</h2><p>${x}</p>`:""}${won(jw)}<div class="btn">')
r('Sırada terfi maçı var.`:""}</p><div class="btn">','Sırada terfi maçı var.`:""}</p>${won(jw)}<div class="btn">')
r('"Sıradaki"}</button>`}</div>`;return}','"Sıradaki"}</button>`}</div>`;arts(e);return pay(jw,e)}')
r('Günlük serin ${U.st} gün.`:""}</p><div class="btn">','Günlük serin ${U.st} gün.`:""}</p>${won(jw)}<div class="btn">')
r('<button data-e="menu">Menü</button></div>`}','<button data-e="menu">Menü</button></div>`;arts(e);pay(jw,e)}')
r('Derslere dön</button></div>`}','Derslere dön</button></div>`;arts(e)}')
r('const l=G.gate/LN|0,win=w===G.me,nw=win&&up(G.gate);','const j0=jeton(),l=G.gate/LN|0,win=w===G.me,nw=win&&up(G.gate);if(nw)setTimeout(()=>pay(jeton()-j0,e),900);')
r('"lg","av","ids","fr"],bare','"lg","av","ids","fr","dc","own"],bare')
r('ids:mIds(a.U.ids,b.U.ids),','ids:mIds(a.U.ids,b.U.ids),dc:Math.max(n(a,"dc"),n(b,"dc")),own:[...new Set([...(Array.isArray(a.U.own)?a.U.own:[]),...(Array.isArray(b.U.own)?b.U.own:[])])].filter(k=>/^[bp]\\d$/.test(k)).sort(),')
r('lg:0,av:[],ids:null,fr:{},fx:[]});','lg:0,av:[],ids:null,fr:{},fx:[],dc:0,own:[],sb:"",sp:""});dress();')
r('U.tcv=1;const back=','U.tcv=1;dress();const back=')
r('function meTab(){','$("shp").onclick=()=>shop();\nfunction meTab(){setTimeout(()=>arts($("me")),0);')
r('$("pastb").onclick=openPast;$("cards").onclick=','$("pastb").onclick=openPast;addEventListener("resize",()=>{if(TABS.some(t=>!$(t).hidden)&&innerWidth!==hW){hW=innerWidth;const y=scrollY;show(LT);scrollTo(0,y)}});let hW=innerWidth;$("cards").onclick=')
# menu: ortada Oyna
m=re.search(r'<nav id="tabs".*?</nav>',h,re.S)[0];B=re.findall(r'<button data-t.*?</button>',m,re.S);h=h.replace(m,m.replace(''.join(B),''.join([B[1],B[2],B[0],B[3],B[4]])))
css=open('stil3.css').read()+open('stil4.css').read();r('<nav id="tabs"','<style>\n'+css+'</style>\n<nav id="tabs"')
r('if(k==="lig")show("puz");','if(k==="lig")$("puz").hidden?show("puz"):openLig(ligNow());')
# logo yedegi de hizli
r('duration:170,easing:"ease-in"','duration:120,easing:"ease-in"');r('duration:260,easing:"cubic-bezier(.2,.9,.3,1.3)"})}},go','duration:160,easing:"ease-out"})}},go');r('`<b>${c}</b>`),1150)','`<b>${c}</b>`),760)');r('lgT=setTimeout(f,2600)},3600)','lgT=setTimeout(f,(f.n=((f.n||0)+1)%3)?450:4300)},2600)')
i=h.index('$("road").onclick=',h.index('const DAY0=')) if 0 else -1
open('page.html','w').write(h)
