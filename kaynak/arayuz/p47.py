# mat etkisi taşın indiği anda başlar, şah zeminle birlikte zıplar, dalga hafifler
import re
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:110]);h=h.replace(a,b)
r('if(a)act($("board"),a.s0,a.m,{flip:o.flip,slow:a.slow,quick:a.quick});','acE=performance.now()+(a?act($("board"),a.s0,a.m,{flip:o.flip,slow:a.slow,quick:a.quick})||0:0)*.94;')
r('let fxEnd=null;' if 'let fxEnd=null;' in h else 'let fxN=0;','let acE=0,'+('fxEnd=null;' if 'let fxEnd=null;' in h else 'fxN=0;'))
r('async function mateFx(t,pw=1){','async function mateFx(t,pw=1,T0=0){')
m=re.search(r'if\(on&&!hit\)\{hit=true;(.*?easing:"linear"\}\))\}',h,re.S);assert m
body=m.group(1);h=h.replace(m.group(0),'')
r('let A,B,K0,K1,K2;','const BG=pw>.8,F=BG?0:120,T1=Math.max(T0,performance.now());let sk=false;setTimeout(()=>{if(id!==fxN||G!==g||$("game").hidden)return;'+body+'},T1+F-performance.now());let A,B,K0,K1,K2;')
r('F=190,BG=pw>.8,E=F+(BG?1600:1050);','E=F+(BG?1500:1050);')
r('let t0=0,hit=false,sk=false;','let t0=T1;')
r('t0||=now;const e=now-t0;','const e=Math.max(0,now-t0);')
r('el.classList.add("fx");requestAnimationFrame(fr)}','const st=()=>{if(id!==fxN||G!==g){cv.remove();removeEventListener("pointerdown",stop,true);return}el.classList.add("fx");requestAnimationFrame(fr)},w0=T1-performance.now();w0>4?setTimeout(st,w0):st()}')
r('w1(z-D*.036)*1.65+w1(z-.5-D*.045)*1.05','w1(z-D*.036)*1.32+w1(z-.48-D*.045)*.55')
r('(BG?22:15)*pw','(BG?17:15)*pw')
# şah zeminle birlikte
r('c.save();c.globalAlpha=v;c.fillStyle=R;c.beginPath();c.roundRect(kx-29,ky-29,58,58,4);','c.save();{const w=wv(0)*pw;c.translate(kx,ky-w*15);c.scale(1+w*.09,1+w*.09);c.translate(-kx,-ky)}c.globalAlpha=v;c.fillStyle=R;c.beginPath();c.roundRect(kx-29,ky-29,58,58,4);')
r('if(CH){const p=Math.min(1,z/.34)','const kw=wv(.12)*pw,kj=Math.max(0,kw)*27+kw*6,kz=1+kw*.1;if(CH){const p=Math.min(1,z/.34)')
r('kg(K1,kx-3*p,ky+3*p,1,1,','kg(K1,kx-3*p,ky+3*p-kj,kz,kz,')
r('kg(K1,kx-3.5*v,ky,1,1,-7*v','kg(K1,kx-3.5*v,ky-kj,kz,kz,-7*v');r('kg(K2,kx+4*v,ky+1.5*v,1,1,9*v','kg(K2,kx+4*v,ky+1.5*v-kj,kz,kz,9*v')
i=h.index('function finale(');j=h.index('if(!ttl)return;',i)
h=h[:i]+'''function finale(t,ttl,sub,soft){const g=G,ok=()=>G===g&&g.over&&vi<0&&!inRv()&&!$("game").hidden,M=g.why==="mat"||soft,wait=M?Math.max(0,acE-performance.now()):0;let d=wait;if(t>=0){if(ok()){if(!M)draw();g.fxT=Date.now()+(calm?0:wait+1900);mateFx(t,M?1:.55,M?acE:0)}g.fell=t;if(calm)draw();d+=calm?100:900}'''+h[j:]
r(',why2==="mat"?650*[1.6,1,.7][U.spd]:350)',')');r(',420*[1.6,1,.7][U.spd],true)',',true)')
open('page.html','w').write(h)
