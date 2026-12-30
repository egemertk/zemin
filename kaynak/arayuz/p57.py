# yükleme animasyonu tek başına oynar: her şey hazır olunca başlar, arkası gizli ve duruyor; 3B tahta ana ekran açıldıktan sonra yüklenir
import re
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:110]);h=h.replace(a,b)
r('#spl.go{','body:has(#spl:not(.go))>:not(#spl){visibility:hidden!important}body:has(#spl:not(.go))>:not(#spl),body:has(#spl:not(.go))>:not(#spl) *{animation-play-state:paused!important}#spl.go{')
r('transition:opacity .38s ease-out}','transition:opacity .2s ease-out}')
r('transition:transform .5s ease-out}','transition:transform 1.15s linear}')
i=h.index('function spl(){');j=h.index('\n',i)
h=h[:i]+'''function spl(){const e=$("spl"),go=()=>{spA=true;if(!$("home").hidden)l3go()};if(!e)return go();const t0=performance.now();let an=0;const bar=v=>e.querySelector("s").style.transform=`scaleX(${v})`,end=()=>{clearInterval(k);window.OLC?.("ana ekran");e.classList.add("go");setTimeout(()=>{e.remove();setTimeout(go,150)},220)},k=setInterval(()=>{const n=performance.now();if(document.querySelector("dialog[open]"))return end();if(!an){if(n-t0>900||im0()&&document.fonts.status==="loaded"){if(calm)return end();an=n;window.OLC?.("animasyon başladı");e.classList.add("an");bar(1)}}else if(n-an>1260)end()},30)}'''+h[j:]
# telefonda ölçüm: yalnız test sitesinde, #olc
r('</style></head><body>','</style></head><body><script>if(/\\/test\\//.test(location.pathname)&&location.hash==="#olc"){history.replaceState(null,"",location.pathname);sessionStorage.removeItem("zemin-ic");const F=[],E=[];let p=0;window.OLC=n=>E.push([n,Math.round(performance.now())]);try{new PerformanceObserver(l=>l.getEntries().forEach(e=>E.push(["iş "+Math.round(e.duration),Math.round(e.startTime)]))).observe({type:"longtask",buffered:true})}catch{}requestAnimationFrame(function f(t){if(p&&t-p>40)F.push([Math.round(p),Math.round(t-p)]);p=t;if(t<9000)return requestAnimationFrame(f);const g=document.createElement("canvas").getContext("webgl"),x=g?.getExtension("WEBGL_debug_renderer_info"),d=document.createElement("pre");d.style.cssText="position:fixed;inset:0;z-index:99999;margin:0;padding:18px;background:#111;color:#fff;font:14px/1.5 monospace;white-space:pre-wrap;overflow:auto";d.textContent="ZEMİN ÖLÇÜM (ekran görüntüsünü gönder)\\n\\nekran kartı: "+(x?g.getParameter(x.UNMASKED_RENDERER_WEBGL):"?")+"\\nekran: "+innerWidth+"x"+innerHeight+" x"+devicePixelRatio+"\\nişlemci: "+navigator.hardwareConcurrency+" bellek: "+(navigator.deviceMemory||"?")+"\\n\\nolaylar:\\n"+E.sort((a,b)=>a[1]-b[1]).map(e=>e[1]+" ms  "+e[0]).join("\\n")+"\\n\\ntakılmalar (an, süre ms):\\n"+(F.map(a=>a.join("  +")).join("\\n")||"yok");document.body.append(d)})}</script>')
r('const say=x=>{if(x.c)splC=true;if(x.ok)','window.OLC?.("3D başladı");const say=x=>{if(x.c)splC=true;if(x.ok)window.OLC?.("3D hazır");if(x.ok)')
r('setTimeout(crowdJoin,1900);setTimeout(accStart,2400)','setTimeout(crowdJoin,2900);setTimeout(accStart,3300)')
open('page.html','w').write(h)
