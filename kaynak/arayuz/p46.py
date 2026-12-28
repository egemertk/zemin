# mat anı daha güçlü, jeton yalnız mata, puanlı sınırı dolunca puansıza geçiş
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:100]);h=h.replace(a,b)
# jeton: mat 1, en çok 10 hamlede mat 2; seri her galibiyetle sürer
r('if(ai&&y!=="mat")return 0;\n','\n')
r('let n=jDay()<10?1:0;','let n=y==="mat"&&jDay()<10?Math.ceil(G.hist.length/2)<=10?2:1:0;if(n===2)HT=" Hızlı mat!";')
r('let SKT="";function onCoin(w,y){SKT="";','let SKT="",HT="";function onCoin(w,y){SKT=HT="";')
r('jw=onCoin(w,why2);x+=SKT','jw=onCoin(w,why2);x+=HT+SKT')
r('U.jw=(U.jw||0)+n;G.jt=n;return n','if(n){U.jw=(U.jw||0)+n;G.jt=n}return n')
r('if(G.jt&&w!==G.me){','if(w!==G.me&&U.sk)U.sk=0;if(G.jt&&w!==G.me){')
# matta daha yüksek ve iki kez dolaşan dalga, uzun sarsıntı ve titreşim
r('E=F+1050;','BG=pw>.8,E=F+(BG?1600:1050);')
r('const wv=D=>{const y=z-D*.036;return y>0?Math.exp(-y*5.2)*Math.sin(y*16.5):0};','const w1=y=>y>0?Math.exp(-y*5.2)*Math.sin(y*16.5):0,wv=D=>BG?w1(z-D*.036)*1.65+w1(z-.5-D*.045)*1.05:w1(z-D*.036);')
r('buzz(pw>.8?pt:[110,40,60,40,30])','buzz(BG?[220,40,160,40,130,50,180,40,90,30,60]:[110,40,60,40,30])')
r('**2*15*pw','**2*(BG?22:15)*pw');r('duration:560*(.6+pw*.4)','duration:BG?1050:560*(.6+pw*.4)')
r('boom(pw);','boom(pw);if(BG)setTimeout(()=>id===fxN&&!sk&&boom(.45),500);')
r('on&&pw>.8&&z<1){const v=Math.sin(Math.min(1,z/.14)*1.571)*(1-z)','on&&BG&&z<1.5){const v=Math.sin(Math.min(1,z/.14)*1.571)*(1-z/1.5)')
r('g.fxT=Date.now()+(calm?0:1700)','g.fxT=Date.now()+(calm?0:2300)')
# puanlı sınırı
r('if(p)invite(p,cfg,CC.size','if(cfg.rt&&fIds(CF,f).some(x=>sameN(x)>=3)){cfg.rt=0;cfg.lm=1}if(p)invite(p,cfg,CC.size')
r('rd:+!!o.cfg.rd};','rd:+!!o.cfg.rd,lm:+!!o.cfg.lm};')
r('{const nc=mk(),cu=!Q.cfg.map;','{if(Q.cfg.rt&&cur.net.fid&&sameN(cur.net.fid)>=3)Q.cfg={...Q.cfg,rt:0,lm:1};const nc=mk(),cu=!Q.cfg.map;')
r('fresh();launch();pub();waitLook()}','fresh();launch();pub();waitLook();if(Q.cfg.lm)tip("Bu arkadaşınla bugünkü 3 puanlı maç doldu, bu maç puansız")}')
r('HT=" Hızlı mat!"','HT=` ${Math.ceil(G.hist.length/2)} hamlede bitirdin, hızlı mat ödülü 2 jeton!`')
r('!!G.net.cfg?.rd&&(y==="mat"','!!G.net.cfg?.rd&&!!G.net.cfg.rt&&(y==="mat"')
open('page.html','w').write(h)
