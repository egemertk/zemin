h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,b)
# yeni mac: yardimlar diger ayarlarda
r('(c.opp==="ai"&&c.map!=="c"?pick("kind","Maç türü",[["p","Puanlı"],["u","Puansız"]],c.kind):"")','""')
r('</svg></summary><div>`+pick("map"','</svg></summary><div>`+(c.opp==="ai"&&c.map!=="c"?pick("kind","Yardımlar",[["p","Kapalı, puanlı"],["u","Açık, puansız"]],c.kind):"")+pick("map"')
r('${mo||c.map!=="r"?"open":""}','${mo||c.map!=="r"||c.opp==="ai"&&c.kind==="u"?"open":""}')
r('"Geri alma, ipucu, tehditler ve','"Yardımlar açık, maç puansız. Geri alma, tehditler ve')
# puan degisimi oyuncunun yaninda
r('x=` Puanın ${d>=0?"+":"−"}${Math.abs(d)}, şimdi ${U.r}.`}','G.dr=d}')
r('G.rated?`${U.r} puan`','G.rated?`${U.r} puan${G.over&&G.dr!==undefined?` <em class="${G.dr<0?"dn":"up"}">${G.dr<0?"−":"+"}${Math.abs(G.dr)}</em>`:""}`')
# denge cubugu solda ince sutun
E='<div id="evb" role="img" hidden><div></div><span></span></div>'
r(E+'<div style="position:relative">','<div id="bwr" style="position:relative">'+E)
i=h.index('const e=$("evb"),q=Math.round(p);');j=h.index('e.setAttribute("aria-label",`Kazanma',i)
h=h[:i]+'''const e=$("evb"),q=Math.round(p),up=q>=50,W="#f0e8d6",B="#0c0d0f";e.style.background=me?W:B;e.firstElementChild.style.cssText=`height:${Math.max(3,Math.min(97,p))}%;background:${me?B:W}`;const l=e.lastElementChild;l.textContent=Math.min(99,up?q:100-q);l.style.cssText=`${up?"top:auto;bottom":"top"}:5px;color:${up===!!me?W:"#1b1c1f"}`;'''+h[j:]
# grafik: cizginin alti benim rengim, ustu rakibin
i=h.index('function graph(n){');j=h.index('\nfunction acc(t)',i)
h=h[:i]+'''function graph(n){const e=$("gr");if(!e)return;const w=e.clientWidth||330,H=92,V=evs(),k=V.length-1,X=i=>14+i/k*(w-28),Y=p=>86-p*.8,me=side0(),A=me?"#101215":"#efe6d3",Z=me?"#efe6d3":"#101215",L=`0 ${Y(V[0]).toFixed(1)}L`+V.map((p,i)=>`${X(i).toFixed(1)} ${Y(p).toFixed(1)}`).join("L")+`L${w} ${Y(V[k]).toFixed(1)}`;e.setAttribute("viewBox",`0 0 ${w} ${H}`);
 e.innerHTML=`<rect width="${w}" height="${H}" fill="${Z}"/><path d="M0 ${H}L${L}L${w} ${H}z" fill="${A}"/><path d="M0 46H${w}" stroke="#8b8d93" stroke-dasharray="3 6"/><path d="M${X(n)} 0V${H}" stroke="#8b8d93" stroke-width="2"/><path d="M${L}" fill="none" stroke="#e0a52e" stroke-width="2.500" stroke-linejoin="round"/>`+G.hist.map((h,i)=>{const T=G.rv.T[i],K=KEY2.includes(T)||T==="ina",o=i+1===n;return K||o?`<circle cx="${X(i+1)}" cy="${Y(V[i+1])}" r="${o?7.5:5}" fill="${TY[T][2]}" stroke="#fff" stroke-width="${o?2.5:1.5}"/>`:""}).join("")}'''+h[j:]
r('</style>\n<nav id="tabs"','''#opts [data-k=size],#opts [data-k=size] .seg{--sc:var(--c2)!important}#opts [data-k=tc],#opts [data-k=tc] .seg{--sc:var(--c0)!important}#opts [data-k=lv],#opts [data-k=lv] .seg,#opts [data-k=kind],#opts [data-k=kind] .seg{--sc:var(--c1)!important}
.row small em{font-style:normal;font-weight:750;font-size:14px}.rv #bwr{margin-left:9px}#evb{position:absolute;left:-20px;top:0;bottom:0;width:15px;height:auto;margin:0;border-radius:8px}#evb div{position:absolute;left:0;right:0;bottom:0;height:50%;transition:height .45s cubic-bezier(.3,.7,.3,1)}#evb span{left:0;right:0;padding:0;text-align:center;font:800 10px/12px Archivo,sans-serif}
#note h2 i,.rw3 span i{display:grid;place-items:center;line-height:1;text-align:center}#note h2 i{font-size:16px;letter-spacing:0}
</style>\n<nav id="tabs"''')
open('page.html','w').write(h)
