# bilgisayarda buyuk tahta + sagda hamle listesi, acilis ekrani
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:80]);h=h.replace(a,b)
PLUS='M0-14V14M-14 0H14M-4-10 0-14l4 4M-4 10l4 4 4-4M-10-4l-4 4 4 4M10-4l4 4-4 4';ELL='M-7 13V-9H9M4-14l5 5-5 5'
g=lambda d,x='':f'<svg viewBox="-30 -30 60 60"><path d="{d}" transform="scale(1.2){x}" fill="none" stroke="#f4eddd" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SPL=('<div id="spl" role="status" aria-label="Zemin yükleniyor"><div><i>'+g(PLUS)+'</i><i>'+g(PLUS,' rotate(45)')+'</i><i>'+g(ELL)+'</i><b><u><svg viewBox="-30 -30 60 60"><path d="M-13 10V-7l7 6 6-11 6 11 7-6V10z" fill="#23252a"/></svg></u></b></div><p><s></s></p></div>'
 '<script>try{if(!window.ZEMIN_APK||sessionStorage.getItem("zemin-ic")==="1"||location.hash.length>1)document.getElementById("spl").remove()}catch{}</script>')
r('</style></head><body>','''
#spl{position:fixed;inset:0;z-index:9999;background:#1b1c1f;display:grid;place-content:center;justify-items:center;gap:38px;transition:opacity .38s ease-out}#spl.go{opacity:0;pointer-events:none}#spl>div{display:flex;gap:9px;position:relative;perspective:700px}#spl i{width:74px;height:74px;border-radius:13px;box-shadow:0 2px 0 #ffffff38 inset,0 -5px 0 #0004 inset,0 14px 20px -8px #000b;animation:splt 3.2s cubic-bezier(.5,0,.3,1) infinite}#spl i:nth-child(1){background:var(--k0)}#spl i:nth-child(2){background:var(--k1);animation-delay:.8s}#spl i:nth-child(3){background:var(--k2);animation-delay:1.6s}#spl i svg{width:100%;height:100%;display:block;opacity:.85}
#spl b{position:absolute;left:0;top:0;width:74px;height:74px;animation:splx 3.2s cubic-bezier(.45,0,.35,1) infinite}#spl u{position:absolute;inset:10px;border-radius:50%;background:radial-gradient(circle at 38% 28%,#fffaf0,#e9dfc8 62%,#c9bc9d);box-shadow:0 5px 0 #a4977a,0 12px 12px #0009;animation:sply .8s infinite}#spl u svg{width:100%;height:100%;transform:scale(1.15)}#spl p{width:240px;height:5px;border-radius:3px;background:#ffffff17;overflow:hidden}#spl s{display:block;height:100%;border-radius:3px;background:#e9b64a;transform:scaleX(.08);transform-origin:left;transition:transform .5s ease-out}
@keyframes splx{0%,6%{transform:none}25%,31%{transform:translateX(83px)}50%,56%{transform:translateX(166px)}75%,81%{transform:translateX(83px)}100%{transform:none}}@keyframes sply{0%,20%,100%{transform:none}60%{transform:translateY(-26px)}}@keyframes splt{0%,8%{transform:none}26%,100%{transform:rotateY(180deg) scaleX(-1)}}
@media(prefers-reduced-motion:reduce){#spl *{animation:none!important}}
</style></head><body>'''+SPL)
r('#hl3{position:absolute;','''@media(min-width:900px){main:has(#game:not([hidden])){max-width:none;padding:14px 24px 20px}#game{--b:max(340px,min(calc(100svh - 158px),calc(100vw - 430px)));grid-template-columns:var(--b) minmax(330px,400px);grid-template-rows:auto 1fr;justify-content:center;column-gap:34px}#game .head{grid-area:1/2}#game #wrap{grid-area:1/1/3/2;max-width:none!important;margin:0}#game #side{grid-area:2/2;min-height:0}#game #lgb{display:none}#game #dock{max-width:none}
#mvl{height:clamp(180px,calc(100svh - 440px),430px);border-radius:24px;background:linear-gradient(#222a34,#1a2028);box-shadow:0 1px 0 #ffffff1c inset,0 12px 22px -14px #000c;padding:12px;overflow:hidden}.rv #mvl{display:none}#game.rv{column-gap:34px}#mvl #log{display:grid;grid-template-columns:1fr 1fr;gap:4px 6px;align-content:start;height:100%;max-height:none;overflow-y:auto;overflow-x:hidden;padding:0;scrollbar-width:thin;scrollbar-color:#46515e #0000;position:relative}#mvl #log button{background:none;text-align:left;min-height:38px;padding:4px 14px;border-radius:14px;font-size:16px;font-weight:600;color:#c9d2d7;border:0}#mvl #log button:hover{background:#ffffff12}#mvl #log button[aria-current=true]{background:var(--ink);color:#1b1c1f}#mvl #log:empty::before{content:"Hamleler burada sıralanacak";grid-column:1/-1;color:#8f9ca4;font-size:15px;padding:9px 14px}}
@media(max-width:899px){#mvl{display:none}}
#hl3{position:absolute;''')
r('<div id="side"><p id="nb"','<div id="side"><div id="mvl"></div><p id="nb"')
r('if($("log").parentNode!==$(rv0?"nav":"lgb"))$(rv0?"nav":"lgb").append($("log"));','const lp=rv0?"nav":innerWidth>=900?"mvl":"lgb";if($("log").parentNode!==$(lp))$(lp).append($("log"));$("mvl").hidden=les||rv0;')
r('$("log").clientWidth+cur.offsetWidth+30}','$("log").clientWidth+cur.offsetWidth+30;if(cur&&lp==="mvl")$("log").scrollTop=cur.offsetTop-$("log").clientHeight/2}')
# yazi tipi ilk cizimi bekletmesin
r('&display=swap">','&display=swap" media="print" onload="this.media=\'all\'">')
# acilis ekrani: 3B oynamaya hazir olunca kapanir, en fazla 5 sn
r('dress();z3Mode();const back=','dress();z3Mode();spl();const back=')
r('function boot(d){','''function spl(){const e=$("spl");if(!e)return;let t=0,p=performance.now(),q=.08;const bar=v=>{if(v>q){q=v;e.querySelector("s").style.transform=`scaleX(${v})`}},end=()=>{clearInterval(k);bar(1);e.classList.add("go");lMsg({go:1});setTimeout(()=>e.remove(),420)},k=setInterval(()=>{const n=performance.now();if(!document.hidden)t+=Math.min(n-p,400);p=n;const im=[...SIM.values()],a=im.every(i=>i.complete),f=document.fonts.status==="loaded",g=document.body.classList.contains("l3");if($("home").hidden||document.querySelector("dialog[open]"))return end();bar(.25+(a?.2:0)+(f?.2:0)+(g?.3:0));if(t>750&&(g&&a&&f||lBad>2||t>5000))end()},60)}
addEventListener("resize",()=>{if(G&&!$("game").hidden&&$("log").parentNode!==$(inRv()?"nav":innerWidth>=900?"mvl":"lgb"))draw()});
function boot(d){''')
open('page.html','w').write(h)
