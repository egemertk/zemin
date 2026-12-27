import re
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,b)
def cut(a,b):
    global h
    i=h.index(a);j=h.index(b,i);x=h[i:j];h=h[:i]+h[j:];return x
# ---- ilk acilis: eski cizim hic gorunmez, 3B hazir olana kadar beklenir
r('window.z3Ready=()=>{','''let z3W=!!window.ZEMIN_APK&&(()=>{try{const g=document.createElement("canvas").getContext("webgl2");g?.getExtension("WEBGL_lose_context")?.loseContext();return!!g}catch{return false}})();document.body.classList.toggle("z3w",z3W);
window.z3Fail=()=>{if(!z3W)return;z3W=false;document.body.classList.remove("z3w");const t=TABS.find(t=>!$(t).hidden);if(t==="home")home();else if(t)arts($(t))};setTimeout(()=>{if(!window.Z3)z3Fail()},9000);
window.z3Ready=()=>{z3W=false;''')
r('cancelAnimationFrame(HERO.raf);heroStart()}arts($(t));dayArt($(t));if($("lgd").open)road()};','cancelAnimationFrame(HERO.raf);heroStart();if(!document.body.classList.contains("z3")){lgT=0;logoRun()}}document.body.classList.remove("z3w");const L=[...$(t).querySelectorAll("canvas[data-art]")];(function f(){const e=L.shift();if(!e)return;if(e.isConnected)artOne(e);setTimeout(f,0)})();dayArt($(t));if($("lgd").open)road()};')
r('function heroStart(){if(window.Z3?.start())return;','function heroStart(){if(z3W||window.Z3?.start())return;')
r('const arts=el=>{for(const e of el.querySelectorAll("canvas[data-art]")){','const arts=el=>{for(const e of el.querySelectorAll("canvas[data-art]"))artOne(e)},artOne=e=>{if(z3W&&e.dataset.art!=="coin")return;{')
i=h.index('ART[e.dataset.art](c,W,h)}}}');h=h[:i]+'ART[e.dataset.art](c,W,h)}}}'+h[i+len('ART[e.dataset.art](c,W,h)}}}'):]
r('function logoRun(){if(lgT||calm)return;','function logoRun(){if(lgT||calm||z3W)return;')
r('if(!ART[e.dataset.art])continue;','if(!ART[e.dataset.art])return;')
# ---- titresim
r('const tock=(c,at=0)=>{','''const buzz=p=>{if(U.vib===false)return;try{navigator.vibrate?.(p)}catch{}};
const boom=(p=1)=>{tone(130,30,.6*p,.6,0,"sine");tone(70,26,.5*p,.9,.02,"triangle");if(!U.snd||!AC)return;try{const t=AC.currentTime,n=AC.sampleRate*.45|0,b=AC.createBuffer(1,n,AC.sampleRate),d=b.getChannelData(0);for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*(1-i/n)**4;const s=AC.createBufferSource(),f=AC.createBiquadFilter(),g=AC.createGain();s.buffer=b;f.type="lowpass";f.frequency.setValueAtTime(5200,t);f.frequency.exponentialRampToValueAtTime(260,t+.4);g.gain.value=.5*p;s.connect(f).connect(g).connect(AC.destination);s.start(t)}catch{}};
const tock=(c,at=0)=>{at?setTimeout(buzz,at*1000,c?40:22):buzz(c?40:22);''')
r('if(check(G.s))tone(620,560,.1,.25,o.slow?.8:.35,"sine")}','if(check(G.s)){tone(620,560,.1,.25,o.slow?.8:.35,"sine");setTimeout(buzz,o.slow?640:o.quick?80:300,[30,70,45])}}')
r('+pick("ch","Satranç','+(navigator.vibrate?pick("vib","Titreşim",[[1,"Açık"],[0,"Kapalı"]],+(U.vib!==false)):"")+pick("ch","Satranç')
# ---- vurus: canvas uzerinde akici cizim
i=h.index('function mateFx(t){');j=h.index('\n$("end").onclick',i)
h=h[:i]+open('vurus.js').read()+h[j+1:]
r('(calm?0:1130*sp)','(calm?0:1700)');r('calm?100:1050*sp','calm?100:1250')
r('mateFx(t)}g.fell=t;','mateFx(t,why==="mat"||soft?1:.55)}g.fell=t;')
r('function finale(t,ttl,sub,wait,soft){','function finale(t,ttl,sub,wait,soft){const why=G.why;')
# ---- geri alma: baslikta, once sorar, rakip dusunurken de calisir
b=cut('<button id="undo">','<button id="hint">')
r('</div></div><button id="cbub" hidden>','</div></div><button id="undo" class="ic" aria-label="Son hamleni geri al" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 14L4 9l5-5M4 9h9.500a6 6 0 0 1 0 12H9" fill="none" stroke="currentColor" stroke-width="2.300" stroke-linecap="round" stroke-linejoin="round"/></svg></button><button id="cbub" hidden>')
r('$("undo").hidden=$("thr").hidden=!pl||!hp;','$("thr").hidden=!pl||!hp;$("undo").hidden=!pl||!hp||G.over||rv0;$("undo").classList.toggle("off",vw||!(duel()?G.hist.some(x=>x.s.t===G.me):G.hist.length));')
r('$("undo").disabled=!human()||!G.hist.length;','')
r('$("undo").onclick=()=>assist(takeBack,"Hamleyi geri al");function takeBack(){if(!human()||!G.hist.length)return;','$("undo").onclick=()=>{if(!G||G.over||$("undo").classList.contains("off"))return;askb("Geri alınsın mı?",G.rated?"Son hamlen silinir, maç puansız olur":duel()?"Rakibin cevabı da geri gider":"Son hamle silinir","Geri al",()=>{G.rated=false;takeBack()})};function takeBack(){if(G.over||!G.hist.length)return;run++;busy=false;vi=-1;')
r('{okf=f;const e=$("ast");e.querySelector("b").textContent=t;e.hidden=false;','return askb(t,"Maç puansız olur","Aç",()=>{G.rated=false;save();draw();tip("Yardımlar açıldı, maç puansız");f()});f()}\nfunction askb(t,s,b,f){{okf=f;const e=$("ast");e.querySelector("b").textContent=t;e.querySelector("small").textContent=s;e.querySelector("em").textContent=b;e.classList.toggle("un",b==="Geri al");e.hidden=false;')
r('<button id="ast" hidden><i>','<button id="ast" hidden><i><svg class="ui" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 14L4 9l5-5M4 9h9.500a6 6 0 0 1 0 12H9" stroke-linejoin="round"/></svg>')
r('okT=setTimeout(astOff,6000);return}f()}','okT=setTimeout(astOff,6000)}}')
r('if(!G||G.over||!f)return;G.rated=false;save();draw();tip("Yardımlar açıldı, maç puansız");f()}','if(!G||G.over||!f)return;f()}')
r('sel=peek=-1;astOff();document.body.classList.add("done");','sel=peek=-1;astOff();$("undo").hidden=true;document.body.classList.add("done");')
h=h.replace(':has(#undo[hidden])',':has(#thr[hidden])')
# ---- mac gecmisi
i=h.index('function openPast(){');j=h.index('function openGame(id)',i);h=h[:i]+open('gecmis.js').read()+h[j:]
r('$("pbody").onclick=e=>{','$("pbody").onclick=e=>{if(e.target.closest("[data-go]"))return openNew("ai");')
r('</style>\n<nav id="tabs"',open('stil6.css').read()+'</style>\n<nav id="tabs"')
open('page.html','w').write(h)
w=open('web.py').read()
if 'z3Fail' not in w:
    w=w.replace('<script async src="zemin3d.js?v={z}"></script>','<script async src="zemin3d.js?v={z}" onerror="z3Fail()"></script>').replace("z=hashlib.sha1(","z=hashlib.sha1(",1)
    a="h+=f'<script async"
    assert a in w; w=w.replace(a,"h=h.replace('<style>',f'<link rel=\"preload\" as=\"script\" href=\"zemin3d.js?v={z}\"><style>',1);"+a)
    open('web.py','w').write(w)
