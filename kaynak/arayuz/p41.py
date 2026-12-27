# telefonda mac ekrani bosluksuz, gorunum resimleri oyundaki 2B taslarla, arkadas penceresi
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]);h=h.replace(a,b)
CSS='''
/* telefonda maç: tahta ekranın enine yayılır, düğmeler alta oturur */
@media(max-width:759px){main:has(#game:not([hidden])){padding:8px 6px calc(10px + env(safe-area-inset-bottom,0px))}main:has(#game.rv:not([hidden])){padding-inline:14px}#game:not(.rv) .head{padding:0 6px}#game:not(.rv) #wrap{max-width:min(560px,max(296px,calc(100svh - 348px)))}#game .row{padding-inline:6px!important}
body:not(.done) #game:not(.rv){min-height:calc(100svh - 18px - env(safe-area-inset-bottom,0px));grid-template-rows:auto auto 1fr auto}body:not(.done) #game:not(.rv) #wrap{align-self:center}body:not(.done) #game:not(.rv) #side{display:flex;flex-direction:column;gap:12px}body:not(.done) #game:not(.rv) #dock{order:9}body:not(.done) #game:not(.rv) #cyc{order:5}
#game:not(.rv) #bwr{margin:3px 0}#game #lgb #log:empty{justify-content:center}#game #lgb #log:empty::before{content:"Hamleler burada sıralanacak";color:#8ea0a9;font-size:14px}
#game:not(.rv) #cyc{gap:5px 7px;font-size:14.5px;font-weight:600;padding:9px 8px;border-radius:18px;background:#0c0e1359}#game:not(.rv) #cyc svg{width:27px;height:27px;border-radius:7px}#game:not(.rv) #cyc span:last-child{flex-basis:100%;justify-content:center;font-size:13px;font-weight:500;color:#9fb0b8}#game:not(.rv) #dock{width:100%;max-width:none}}
@media(max-width:759px) and (max-height:679px){#game:not(.rv) #cyc span:last-child{display:none}}
/* görünüm resimleri */
.shg svg.sv,#shp svg.sv{display:block;border-radius:9px;box-shadow:0 0 0 3px #101216,0 6px 12px -2px #000a}.shg svg.sv{width:114px;margin:6px 0 8px}#shp svg.sv{width:84px;flex:none;margin:3px}
/* arkadaş penceresi */
#frd,#chal,#invd,#ppl{border-radius:28px;padding:18px;border-color:#ffffff1a;background:linear-gradient(#262c35,#191d23)}#frd{max-height:86svh;overscroll-behavior:contain}
#frd .ft{display:flex;align-items:center;gap:12px;margin-bottom:14px}#frd .ft .av{width:54px;height:54px;font-size:23px;flex:none}#frd .ft>div{flex:1;min-width:0}#frd .ft h2{font-size:22px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}#frd .ft small{font-size:14.5px;color:#a9b6bd}#frd .ft small.b{color:#8fd46a}#frd .ft small.o{color:#f0c15a}#frd .ft .x{width:42px;height:42px;min-height:42px;padding:0;border:0;border-radius:50%;display:grid;place-items:center;flex:none;background:#0c0e1380;align-self:flex-start}#frd .ft .x svg{width:22px;height:22px}
#frd .sk{border-radius:24px;padding:15px 16px 16px;background:radial-gradient(120% 130% at 20% 0,#2f7391,#1d3f55 60%,#1a2c3b);box-shadow:0 1px 0 #ffffff33 inset,0 10px 18px -10px #000}#frd .sk>div:first-child{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;text-align:center;gap:8px}#frd .sk b{display:block;font-size:40px;line-height:1;font-weight:800;font-stretch:112%}#frd .sk span{font-size:14.5px;color:#d3e2e9;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}#frd .sk em{font-style:normal;font-size:13.5px;color:#d3e2e9;background:#0003;border-radius:14px;padding:5px 11px;white-space:nowrap}
#frd .bars{display:flex;gap:3px;height:9px;margin-top:14px}#frd .bars i{border-radius:5px;min-width:5px}
#frd h3{margin:17px 4px 9px;font-size:15px;color:#b9c6cc}#frd #frb .pm{margin-bottom:9px}#frd .fe{text-align:center;padding:20px 12px;color:#b9c6cc;font-size:15px}
#frg{width:100%;min-height:56px;margin-top:8px;font-size:18px}#frd .main,#chal .main,#invd .main,#ppl .main{border:0;border-radius:24px;background:linear-gradient(#ffdc86,#e9a828);color:#2a1b02;font-weight:800;box-shadow:0 1px 0 #fff8 inset,0 6px 12px -2px #0008}#frx{display:block;margin:9px auto 0;min-height:42px;border:0;background:none;color:#f0a596;font-size:14.5px}
#frd .fb{position:sticky;bottom:-18px;margin:0 -18px -18px;padding:10px 18px 12px;background:linear-gradient(#191d2300,#191d23 16px)}
#chal button:not(.main):not([data-v]),#invd button:not(.main){border:0;border-radius:24px;background:linear-gradient(#475464,#313b47)}#chal .two button,#invd button{min-height:52px;margin:0}
'''
r('#hl3{position:absolute;',CSS.strip('\n')+'\n#hl3{position:absolute;',h.count('#hl3{position:absolute;'))
# --- 2B gorunum resmi
r('function setPic(e,k){','''/* oyundaki kare ve taşların aynısı, takımın kendi renkleriyle */
function setSvg(k){const s=SETS[k],C=s[1]==="b"?s[3]:COL,P=s[1]==="p"?s[3]:PCS,q=s[1]==="p",id="s"+k,G=[["gw",0],["gb",1],["cw",0],["cbg",1]].map(([g,i])=>{const e=$(g).cloneNode(true),c=P[i];e.id=id+g;[c[1],c[0],c[2]].forEach((x,j)=>e.children[j].setAttribute("stop-color",x));return e.outerHTML}).join(""),T=[1,0,2,2,1,0],M=q?[-1,-2,-1,1,2,1]:[-1,0,0,0,0,1];let t="";const ds=(v,kk)=>disc(v,kk).replace(/url\\(#(gw|gb|cw|cbg)\\)/g,(_,g)=>`url(#${id}${g})`);
 T.forEach((n,i)=>{t+=`<g transform="translate(${i%3*60+30} ${(i/3|0)*60+30})"><rect x="-29.300" y="-29.300" width="58.600" height="58.600" rx="4" fill="${C[n]}"/><rect x="-29.300" y="-29.300" width="58.600" height="58.600" rx="4" fill="url(#gt)"/>${M[i]?ds(M[i],n):glyph(n,"#f4eddd",3,1,'opacity=".62"')}</g>`});return`<svg class="sv" data-sv="${k}" viewBox="0 0 180 120" aria-hidden="true"><defs>${G}</defs>${t}</svg>`}
function setPic(e,k){''')
r('<canvas data-set="${k}" aria-hidden="true"></canvas>','${setSvg(k)}')
r(' for(const e of $("shb").querySelectorAll("canvas[data-set]"))setPic(e,e.dataset.set);cusUI()}',' cusUI()}')
r('const c=$("shb").querySelector(`canvas[data-set="${t}9"]`);if(c)setPic(c,t+"9");','for(const c of $("shb").querySelectorAll("svg[data-sv]"))c.outerHTML=setSvg(c.dataset.sv);')
r('<canvas data-set="p1" class="art" aria-hidden="true"></canvas><span><b>Zemin ve taş takımları</b>','<i id="shpi"></i><span><b>Zemin ve taş takımları</b>')
i=h.index('setPic($("shp")');j=h.index('},0);',i);h=h[:i]+'$("shpi").innerHTML=setSvg(U.sp||"p0")'+h[j:]
r('const w=v>0,g=w?"#23252a":"#f4eddd",K=Math.abs(v)===2,R=K?25:22.5;return`<ellipse','const w=v>0,g=(U.sp||"p0")!=="p0"?PCS[w?0:1][3]:w?"#23252a":"#f4eddd",K=Math.abs(v)===2,R=K?25:22.5;return`<ellipse')
# --- arkadas penceresi
i=h.index('<dialog id="frd">');j=h.index('</dialog>',i)
h=h[:i]+'<dialog id="frd" aria-labelledby="frh"><div class="ft"><span class="av" id="fra"></span><div><h2 id="frh"></h2><small id="frs2"></small></div><button id="frk" class="x" aria-label="Kapat"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="2.600" stroke-linecap="round"/></svg></button></div><div id="frb"></div><div class="fb"><button id="frg" class="main">Meydan oku</button><button id="frx">Listeden çıkar</button></div>'+h[j:]
i=h.index('function frOpen(i){');j=h.index('\n',i)
h=h[:i]+'''function frOpen(i){const f=U.fr[i],n=frName(i,f),L=vsG(i,f),[w,l,d]=vsS(L),p=frPeer(i,f),c=!p?"":p.presence.a==="o"?"o":"b";$("frh").textContent=n;$("fra").textContent=n[0].toLocaleUpperCase("tr");$("fra").className="av "+c;$("frs2").className=c;$("frs2").textContent=c==="b"?"Çevrimiçi":c?"Şu an oyunda":"Çevrimdışı";
 $("frb").innerHTML=L.length?`<div class="sk"><div><div><b>${w}</b><span>Sen</span></div><em>${d?`${d} berabere`:`${L.length} maç`}</em><div><b>${l}</b><span>${esc(n)}</span></div></div><div class="bars">${[[w,"#7fc25a"],[d,"#aab4ba"],[l,"#e06a52"]].map(([k,c])=>k?`<i style="flex:${k};background:${c}"></i>`:"").join("")}</div></div><h3>Aranızdaki maçlar</h3>${L.slice(0,30).map(m=>`<div class="pm ${ends(m)}"><button data-m="${esc(m.id)}"><canvas data-th="${esc(m.id)}" aria-hidden="true"></canvas><span><b>${pres(m)}</b><small>${new Date(m.at).toLocaleDateString("tr",{day:"numeric",month:"long"})}${WHY[m.why]?`, ${WHY[m.why]}`:""}</small><i><u>${Math.ceil(m.log.length/2)} hamle</u></i></span></button></div>`).join("")}`:'<div class="fe">Aranızda henüz biten maç yok. İlk maçı sen başlat.</div>';
 $("frd").dataset.i=i;$("frx").textContent="Listeden çıkar";delete $("frx").dataset.s;$("frd").showModal();$("frd").scrollTop=0;$("frb").querySelectorAll("[data-th]").forEach(mini)}'''+h[j:]
open('page.html','w').write(h)
