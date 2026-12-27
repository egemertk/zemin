h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,b)
# hamleler baslik satirinda: tahtanin ustunde bosluk kalmaz, ilk hamlede de hicbir sey kaymaz
r('<div id="lgb"><div id="log"></div></div>','')
r('<h2 id="ttl"></h2>','<div id="hmid"><h2 id="ttl"></h2><div id="lgb"><div id="log"></div></div></div>')
# dalga: altin yok, hizli, kareler havalanir
i=h.index('const T=q.querySelector(".t"),f=T.getAttribute("fill"),W=');j=h.index('}})}}',i)
h=h[:i]+'const W={duration:330*sp,delay:(40+d*46)*sp,easing:"ease-in-out"},K=[{transform:"none"},{transform:"translateY(-10px) scale(1.07)",offset:.42},{transform:"translateY(1.500px) scale(.985)",offset:.8},{transform:"none"}];if(d){for(const x of q.children)x.animate(K,W);el.querySelector(`[data-p="${i}"]>g`)?.animate([{transform:"none"},{transform:"translateY(-15px)",offset:.42},{transform:"translateY(1.500px)",offset:.8},{transform:"none"}],W)}'+h[j+1:]
r('const gold="#f0b93a",ns="http://www.w3.org/2000/svg",R=','const ns="http://www.w3.org/2000/svg",R=')
i=h.index('function mateFx(t){');j=h.index('/* ',i) if '/* ' in h[i:i+4000] else i+4000
m=h[i:h.index('\n$("end").onclick',i)];q=m.replace('sp=[1.6,1,.6][U.spd]','sp=[1.3,1,.7][U.spd]').replace('duration:420*sp','duration:240*sp').replace('duration:430*sp','duration:300*sp').replace('.3*sp)','.16*sp)')
a=q.index(' const ns=');b=q.index(' el.insertBefore(H,');q=q[:a]+q[b:]
a=q.index('  [...R.children]');b=q.index('\n',a);q=q[:a]+q[b+1:]
assert 'R.' not in q,q
h=h.replace(m,q)
r('sp=[1.6,1,.6][U.spd];let d=wait;','sp=[1.3,1,.7][U.spd];let d=wait;');r('(calm?0:2150*sp)','(calm?0:1130*sp)');r('calm?100:2050*sp','calm?100:1050*sp')
r('</style>\n<nav id="tabs"','''#hmid{flex:1;min-width:0;height:46px;display:grid;align-content:center;gap:1px}#game .head #ttl{font-size:18px;line-height:1.2;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#hmid:has(#lgb:not([hidden]) button) #ttl{font-size:13px;font-weight:600;font-stretch:100%;color:#b3c1c8;line-height:1.15}#hmid:not(:has(#log button)) #lgb{display:none}#lgb{height:29px;margin:0 0 0 -8px;min-width:0;-webkit-mask:linear-gradient(90deg,#0000,#000 8px calc(100% - 16px),#0000);mask:linear-gradient(90deg,#0000,#000 8px calc(100% - 16px),#0000)}#lgb #log{min-height:29px;padding:0 12px 0 6px;gap:1px}#lgb #log button{min-height:28px;padding:1px 8px;font-size:14px}
#game:not(.rv) #top{margin-bottom:8px}#game:not(.rv) #bot{margin-top:9px}
#dock{padding:6px 6px 5px;border-radius:22px}#game:not(.rv) #dock button{gap:2px;font-size:12.5px}#dock i{width:42px;height:32px;border-radius:16px}#dock svg{width:20px;height:20px}
/* az dugme varsa simge ile yazi yan yana, serit alcalir */
#game:not(.rv) #dock:has(#undo[hidden]),#game:not(.rv) #dock:has(#ctl[hidden]){gap:7px;padding:6px}#game:not(.rv) #dock:has(#undo[hidden]) button,#game:not(.rv) #dock:has(#ctl[hidden]) button{display:flex;align-items:center;justify-content:center;gap:7px;height:36px;font-size:15px;border-radius:18px;background:linear-gradient(#475464,#313b47)!important;box-shadow:0 1px 0 #ffffff33 inset,0 3px 6px #0006}#game:not(.rv) #dock:has(#undo[hidden]) button:disabled,#game:not(.rv) #dock:has(#ctl[hidden]) button:disabled{background:#262d36!important;box-shadow:none}#dock:has(#undo[hidden]) i,#dock:has(#ctl[hidden]) i{width:auto!important;height:auto!important;background:none!important;box-shadow:none!important;color:inherit!important}#game:not(.rv) #dock:has(#undo[hidden]) #quit{background:linear-gradient(#9a4a45,#6d2f30)!important}#game:not(.rv) #dock:has(#undo[hidden]) .glow,#game:not(.rv) #dock:has(#ctl[hidden]) .glow{background:linear-gradient(#ffdc86,#e9a828)!important;color:#2a1b02!important}#game:not(.rv) #dock [data-n="+"]{order:0}#game:not(.rv) #dock:has(#undo[hidden]) [data-n="+"],#game:not(.rv) #dock:has(#ctl[hidden]) [data-n="+"]{flex-direction:row-reverse}
.done #game:not(.rv) #end{order:0}
/* incelemede tahta tam genislik */
@media(max-width:759px){.rv #wrap{max-width:560px!important}}
/* renk secimi */
#new #opts [data-k=side]{gap:7px!important;padding:7px!important}#new #opts [data-k=side] button{min-height:46px!important;font-weight:700;transition:box-shadow .15s!important}#new #opts [data-k=side] button[data-v=w]{background:linear-gradient(#fffaf0,#e9dfc8)!important;color:#1b1c1f!important}#new #opts [data-k=side] button[data-v=b]{background:linear-gradient(#34373e,#17181b)!important;color:#f6efdf!important}#new #opts [data-k=side] button[data-v=r]{color:#0000!important;background-image:linear-gradient(115deg,#1b1c1f 50%,#f6efdf 50%),linear-gradient(115deg,#f3ead6 50%,#1d1e22 50%)!important;background-color:#0000!important;background-origin:border-box!important;-webkit-background-clip:text,border-box!important;background-clip:text,border-box!important}#new #opts [data-k=side] button{border:0!important;box-shadow:0 0 0 1px #ffffff2b!important}#new #opts [data-k=side] button[aria-pressed=true]{box-shadow:0 0 0 3px #f0b93a!important}
</style>\n<nav id="tabs"''')
r('$("say").hidden=!talk||vw;','$("say").hidden=!talk||vw||G.over&&G.mode==="puzzle";')
open('page.html','w').write(h)
