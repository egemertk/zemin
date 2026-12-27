h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,b)
# satranç taşı görünümü: kendi çizimimiz. 0 kale 1 fil 2 at 3 şah 4 eldeki taş (piyon)
r('function disc(v,k){const w=v>0,','''const MN_B='<path d="M-15 23h30v-3.500c0-2.300-1.600-3.600-3.600-4.500h-22.800c-2 .9-3.600 2.200-3.600 4.500z"/>',MNS=[
 ['<path d="M-9.500 15L-7.500-6h15L9.500 15z"/><path d="M-12.500-20.500h6v4.500h3.700v-4.500h5.600v4.500h3.700v-4.500h6v11L8.500-5h-17l-4-4.500z"/>','M-8 -5h16'],
 ['<path d="M-10 15c1.500-5 5-7 5-14H5c0 7 3.500 9 5 14z"/><path d="M0-19.500c6 4.500 9.300 9.300 9.300 14C9.300-1.700 6.500.5 0 .5S-9.300-1.700-9.300-5.500c0-4.700 3.300-9.500 9.300-14z"/><circle cy="-21" r="3.200"/>','M-7 .5H7M.5-7.500L5-13'],
 ['<path d="M-10.500 15C-10 7-.5 3.500-.5-4.500c-3.200 2.300-6.300 2.500-8.300 5.300-1.500 2.200-4.300 2.300-6 .2-1.600-2-1.200-4.300.2-6.300L-8.500-15l.3-7.500 6.200 4.300C8-18.500 14-9.500 13.300 3c-.3 4.500-1.300 8-1.300 12z"/>','M3-13.500C8-9.500 9.500-3 8.300 4.500M-6.300-10.300h.1'],
 ['<path d="M-10 15c2-6 4-9 4-15H6c0 6 2 9 4 15z"/><path d="M-9 1.500C-16-8-9.500-14.500 0-9.500 9.500-14.500 16-8 9 1.500z"/><path d="M-1.700-10v-5.300h-4.600v-3.600h4.600v-4.300h3.400v4.300h4.600v3.600H1.700v5.300z"/>','M-8.500 1.500h17M0-9v7'],
 ['<path d="M-9.500 15c2.500-5 4.500-8 4.500-14H5c0 6 2 9 4.500 14z"/><circle cy="-6.500" r="8.300"/>','M-6 1.500H6']];
function man(v,k){const w=v>0,K=Math.abs(v)===2,[b,l]=MNS[K?3:k??4];return`<ellipse cx="1.500" cy="22" rx="17" ry="5" fill="#0006"/><g transform="translate(0 ${K?1:.5}) scale(${K?1.06:1})" fill="url(#${w?"cw":"cb"})" stroke="${w?"#2c2620":"#e6dcc7"}" stroke-width="${w?1.700:1.300}" stroke-linejoin="round">${MN_B}${b}<path d="${l}" fill="none" stroke="${w?"#2c2620":"#f4eddd"}" stroke-width="${k===2&&!K?2.200:1.700}" stroke-linecap="round"/></g>`}
function disc(v,k){if(U.ch)return man(v,k);const w=v>0,''')
r('<radialGradient id="gw"','<linearGradient id="cw" gradientUnits="userSpaceOnUse" x1="-14" x2="15" y1="-8" y2="6"><stop offset="0" stop-color="#fffaf0"/><stop offset=".5" stop-color="#f1e7d2"/><stop offset="1" stop-color="#bdb096"/></linearGradient><linearGradient id="cb" gradientUnits="userSpaceOnUse" x1="-14" x2="15" y1="-8" y2="6"><stop offset="0" stop-color="#565b66"/><stop offset=".45" stop-color="#2a2c31"/><stop offset="1" stop-color="#121316"/></linearGradient><radialGradient id="gw"')
r('s[2].setAttribute("stop-color",c[2])});cyc()}','s[2].setAttribute("stop-color",c[2]);const q=$(i?"cb":"cw").children;q[0].setAttribute("stop-color",c[1]);q[1].setAttribute("stop-color",c[0]);q[2].setAttribute("stop-color",c[2])});cyc()}')
# biçim değişimi: taş yerine oturunca eski biçim söner, yenisi belirir
r('pointer-events="none"><g>${disc(p,k)}`','pointer-events="none"><g><g class="mn">${disc(p,k)}</g>`')
r(' if(a===DROP){g.animate(',''' if(U.ch&&(a===DROP||Math.abs(s0.p[a])===1&&s0.s[a]!==s0.s[b])){const n=g.querySelector(".mn"),O=document.createElementNS("http://www.w3.org/2000/svg","g"),at=pre+dur*(a===DROP?1.05:.82),q=Math.max(130,190*sp);O.innerHTML=disc(s0.t?-1:1,a===DROP?undefined:s0.s[a]);g.insertBefore(O,n);O.animate([{opacity:1,transform:"none"},{opacity:0,transform:"scale(.72,1.12)"}],{duration:q*.6,delay:at,fill:"both",easing:"ease-in"}).onfinish=()=>O.remove();n.animate([{opacity:0,transform:"scale(.72,1.12)"},{opacity:1,transform:"scale(1.09)",offset:.6},{opacity:1,transform:"none"}],{duration:q,delay:at+q*.35,fill:"backwards",easing:"ease-out"})}
 if(a===DROP){g.animate(''')
r('+pick("spd","Hamle animasyonu"','+pick("ch","Satranç taşları görünümünü kullan",[[0,"Kapalı"],[1,"Açık"]],+!!U.ch)+`<div class="mnp" aria-hidden="true">${[0,1,2].map(k=>`<svg viewBox="-30 -30 60 60" style="background:${COL[k]}">${disc(k===1?-1:1,k)}</svg>`).join("")}<svg viewBox="-30 -30 60 60" style="background:${COL[0]}">${disc(-2)}</svg></div><p class="note" style="margin:0 0 6px">${U.ch?"Taş, geldiği karenin satranç taşına dönüşür. Kurallar aynı.":"Açarsan taş, geldiği karenin satranç taşına dönüşür. Kurallar aynı."}</p>`+pick("spd","Hamle animasyonu"')
r('save();sets();if(G)draw()};','save();sets();if(G)draw();if(k==="ch"){const t=TABS.find(t=>!$(t).hidden);if(t){const y=scrollY;show(t);scrollTo(0,y)}}};')
r('</style>\n<nav id="tabs"','.mnp{display:grid;grid-template-columns:repeat(4,1fr);gap:7px;margin:9px 0 8px}.mnp svg{width:100%;border-radius:7px;box-shadow:0 3px 8px #0006}</style>\n<nav id="tabs"')

r('window.ZG={','window.ZG={get ch(){return!!U.ch},')
open('page.html','w').write(h)
