# bitiş animasyonu dokunmayla kesilmez, bitene kadar ileri geri de beklenir
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:110]);h=h.replace(a,b)
r('const stop=()=>{sk=true};addEventListener("pointerdown",stop,true);','')
r('removeEventListener("pointerdown",stop,true);','',2)
r('Dokununca geçer */','Dokunma kesmez, sonuna kadar oynar */')
r('function over(w,why2){if(G.over)return;','const fxOn=()=>!!G&&G.over&&vi<0&&G.fxT>Date.now();function over(w,why2){if(G.over)return;clean();')
r('$("lgb").onclick=$("mvl").onclick=$("nav").onclick=e=>{const b=e.target.closest("button");if(!b)return;','$("lgb").onclick=$("mvl").onclick=$("nav").onclick=e=>{const b=e.target.closest("button");if(!b||fxOn())return;')
r('$("dlg").open)return;if(e.key==="ArrowLeft")','$("dlg").open||fxOn())return;if(e.key==="ArrowLeft")')
open('page.html','w').write(h)
