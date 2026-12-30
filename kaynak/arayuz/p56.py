# açılış: önce kısa animasyon tek başına oynar, ağır 3B hazırlık o bitince başlar
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:110]);h=h.replace(a,b)
r('animation:splt 3.2s cubic-bezier(.5,0,.3,1) infinite}','}');r('#spl i:nth-child(2){background:var(--k1);animation-delay:.8s}','#spl i:nth-child(2){background:var(--k1)}');r('#spl i:nth-child(3){background:var(--k2);animation-delay:1.6s}','#spl i:nth-child(3){background:var(--k2)}')
r('animation:splx 3.2s cubic-bezier(.45,0,.35,1) infinite}','}');r('animation:sply .8s infinite}','}')
r('@keyframes splx{0%,6%{transform:none}25%,31%{transform:translateX(83px)}50%,56%{transform:translateX(166px)}75%,81%{transform:translateX(83px)}100%{transform:none}}','#spl.an b{animation:splx 1.15s cubic-bezier(.45,0,.35,1) forwards}#spl.an u{animation:sply .575s 2}#spl.an i{animation:splt .5s .12s cubic-bezier(.5,0,.3,1) forwards}#spl.an i:nth-child(2){animation-delay:.7s}#spl.an i:nth-child(3){animation:none}@keyframes splx{0%,6%{transform:none}46%,56%{transform:translateX(83px)}96%,100%{transform:translateX(166px)}}')
r('@keyframes splt{0%,8%{transform:none}26%,100%{transform:rotateY(180deg) scaleX(-1)}}','@keyframes splt{from{transform:none}to{transform:rotateY(180deg) scaleX(-1)}}')
r('function l3go(){if(!WEB||lBad>2)return;','let spA=false;function l3go(){if(!WEB||lBad>2||!spA&&$("spl")&&!$("spl").classList.contains("go"))return;')
r('function spl(){const e=$("spl");if(!e)return;','function spl(){const e=$("spl");if(!e)return;const hz=()=>{spA=true;if(!$("home").hidden)l3go()};if(calm)hz();else requestAnimationFrame(()=>requestAnimationFrame(()=>{e.classList.add("an");setTimeout(hz,1230)}));')
r('return end();bar(.25','{spA=true;return end()}bar(.25');r('if(rt>700&&(g&&a','if(spA&&(g&&a')
open('page.html','w').write(h)
