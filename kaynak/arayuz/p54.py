# Önceki / Sonraki basılı tutulunca seri gider
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:110]);h=h.replace(a,b)
r('addEventListener("keydown",e=>{if($("game").hidden||!G||/INPUT|SELECT/','''{let t=0,held=false;const stop=()=>{clearTimeout(t);t=0};
addEventListener("pointerdown",e=>{stop();held=false;const b=e.target.closest?.('[data-n="-"],[data-n="+"]');if(!b||e.button||!G)return;const g=G,d=b.dataset.n==="-"?-1:1;t=setTimeout(function go(){if(G!==g||$("game").hidden||document.querySelector("dialog[open]"))return stop();held=true;if(d<0?vi===0||!G.hist.length:vi<0)return stop();if(!fxOn())step(d);t=setTimeout(go,120)},380)},true);
for(const n of["pointerup","pointercancel","blur"])addEventListener(n,stop,true);
addEventListener("click",e=>{if(held&&e.target.closest?.("[data-n]")){held=false;e.stopPropagation();e.preventDefault()}},true);
addEventListener("contextmenu",e=>{if(e.target.closest?.("[data-n]"))e.preventDefault()})}
addEventListener("keydown",e=>{if($("game").hidden||!G||/INPUT|SELECT/''')
r('#tip{pointer-events:none}','[data-n]{user-select:none;-webkit-user-select:none;-webkit-touch-callout:none;touch-action:manipulation}#tip{pointer-events:none}')
open('page.html','w').write(h)
