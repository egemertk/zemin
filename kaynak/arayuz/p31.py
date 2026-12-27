h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,b)
X='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="2.600" stroke-linecap="round"/></svg>'
r('<dialog id="shop"><div class="inl" style="align-items:center"><h2 style="flex:1;margin:0">Görünüm</h2><button class="jet" tabindex="-1"></button></div>','<dialog id="shop"><div class="sth"><h2 style="flex:1">Görünüm</h2><button class="jet" tabindex="-1"></button><button id="shc" class="x" aria-label="Kapat">'+X+'</button></div>')
r('$("shx").onclick=()=>$("shop").close();','$("shc").onclick=$("shx").onclick=()=>$("shop").close();')
# sureler: suresiz, 3+2, 5+3, 10+5
r('const QT=["3+2","5+3","10+5"],','const TCS=["0","3+2","5+3","10+5"],QT=["3+2","5+3","10+5"],')
r('function form(){const c=U.cfg,','function form(){const c=U.cfg;if(!TCS.includes(c.tc))c.tc="5+3";const ')
r('+pick("tc","Süre, dakika + hamle başına saniye",Object.keys(TC).map(','+pick("tc","Süre, dakika + hamle başına saniye",TCS.map(')
r('$("rts").innerHTML=Object.keys(TC).map(','$("rts").innerHTML=TCS.map(')
r('$("cards").innerHTML=(U.les?','if(!TCS.includes(U.cfg.tc))U.cfg.tc="5+3";$("cards").innerHTML=(U.les?')
# cark
i=h.index('<button data-set class="hset"');j=h.index('</button>',i)
import math
P=[]
for k in range(8):
    a=k*math.pi/4
    for da,R in((-.27,7.3),(-.17,10.3),(.17,10.3),(.27,7.3)):P.append(f'{12+R*math.sin(a+da):.2f} {12-R*math.cos(a+da):.2f}')
h=h[:i]+'<button data-set class="hset" aria-label="Ayarlar"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M'+'L'.join(P)+'z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><circle cx="12" cy="12" r="3.100" fill="none" stroke="currentColor" stroke-width="2"/></svg>'+h[j:]
r('</style>\n<nav id="tabs"','#shop{padding-top:0}#shop .sth{gap:9px}#shop .jet{margin:0}#tb .hset{margin-left:0!important}#tb .hset svg{width:23px;height:23px}#rts{grid-template-columns:repeat(4,1fr)}#opts [data-k=tc]{--n:4!important}#me .rth{margin-bottom:0}\n</style>\n<nav id="tabs"')
open('page.html','w').write(h)
