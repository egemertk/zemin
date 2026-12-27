# tahta golgesi alttaki satiri karartmasin, acilis animasyonu akici, yeni ikon adi
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]);h=h.replace(a,b)
r('#board{box-shadow:0 18px 34px -10px #000c}','#board{box-shadow:0 2px 5px #0007}')
r('k3:["Üç boyutlu"','k3:["Mücevherli taç"')
r('#spl{position:fixed;','#spl:not(.run) *{animation-play-state:paused!important}#spl i,#spl b,#spl u{will-change:transform;backface-visibility:visible}#spl{position:fixed;')
r('const say=x=>{if(x.ok)','const say=x=>{if(x.c)splC=true;if(x.ok)')
r('function spl(){','let splC=false;const im0=()=>[...SIM.values()].every(i=>i.complete);function spl(){')
r('let t=0,p=performance.now(),q=.08;','let t=0,rt=0,p=performance.now(),q=.08;')
r('if(!document.hidden)t+=Math.min(n-p,400);p=n;','const dn=document.hidden?0:Math.min(n-p,400);t+=dn;p=n;/* ağır hazırlık bitene kadar kareler durur, sonra kesintisiz oynar */if(rt)rt+=dn;else if(t>200&&(document.body.classList.contains("l3")&&im0()||lBad>2)||t>1100){e.classList.add("run");rt=1}')
r('if(t>750&&(g&&a&&f||lBad>2||t>5000))end()','if(rt>700&&(g&&a&&f&&rt%800<130||lBad>2||t>5000))end()')
r(' },60)}\n' if ' },60)}\n' in h else '},60)}\naddEventListener("resize"','},40)}\naddEventListener("resize"')
r('quiet:calm,on:lOn}','quiet:calm,on:lOn,hold:!!$("spl")&&!$("spl").classList.contains("go")}')
open('page.html','w').write(h)
