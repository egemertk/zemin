import hashlib,glob,re
S='/home/claude/pwa/site/';LV=hashlib.sha1(b''.join(open(f,'rb').read() for f in sorted(glob.glob(S+'l3*')+glob.glob(S+'g[01]?.webp')+[S+'lg.webp']))).hexdigest()[:8]
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,b)
i=h.index('/* ana sahne filmi */');j=h.index('const artOne=',i)
h=h[:i]+'''/* ana sahne: ayrı işlemde çalışan hafif 3B (l3.js); sayfa bununla hiç beklemez */
let LW=null,lcv=null,lOn=false,lSt="",lSee=true,lIO=null,lBad=0;const lMsg=(d,t)=>LW&&(LW.postMessage?LW.postMessage(d,t||[]):LW.msg(d));
function lState(){const H=$("hero"),R=H.getBoundingClientRect(),w=H.clientWidth,h=H.clientHeight;return{w,h,dpr:Math.min(3,devicePixelRatio||1),ch:chV(),wide:w>700,C:COL.map(c=>hsl(c,1.22)),PC:PCS.map(p=>[...p]),logo:[...$("logo").children].map(e=>{let x=e.offsetLeft,y=e.offsetTop,p=e.offsetParent;while(p&&p!==H){x+=p.offsetLeft;y+=p.offsetTop;p=p.offsetParent}return[x,y,e.offsetWidth]})}}
const lWant=()=>!$("home").hidden&&lSee&&!document.hidden;
function lTog(){const o=lWant();if(o!==lOn&&LW){lOn=o;lMsg({on:o})}}
function lEnd(){document.body.classList.remove("l3");LW?.terminate?.();LW=null;lcv?.remove();lcv=null;lOn=false;lSt=""}
function l3go(){if(!WEB||lBad>2)return;const st=lState(),k=JSON.stringify(st);if(!st.w)return;if(LW){if(k!==lSt){lSt=k;lMsg({st})}return lTog()}
 lSt=k;const c=lcv=document.createElement("canvas");c.id="hl3";c.setAttribute("aria-hidden","true");$("hero").prepend(c);const say=x=>{if(x.ok)document.body.classList.add("l3");if(x.err||x.lost){lBad++;lEnd();if(x.lost)setTimeout(()=>lWant()&&l3go(),1200)}};lOn=lWant();const m={v:"%LV",st,quiet:calm,on:lOn};
 if(!lIO){lIO=new IntersectionObserver(E=>{for(const x of E)lSee=x.isIntersecting;lTog()});lIO.observe($("hero"));document.addEventListener("visibilitychange",lTog)}
 if(c.transferControlToOffscreen&&window.Worker){try{const o=c.transferControlToOffscreen(),w=LW=new Worker("l3.js?v=%LV");w.onmessage=e=>{if(LW===w)say(e.data)};w.onerror=()=>{if(LW===w)say({err:1})};w.postMessage({...m,cv:o},[o]);return}catch{lEnd();lBad=9;return}}
 LW={msg(d){this.q?this.q.push(d):window.L3.msg(d)},q:[]};const s=document.createElement("script");s.src="l3.js?v=%LV";s.onload=()=>{const q=LW.q;LW.q=null;L3.out=say;L3.msg({...m,cv:c});q.forEach(d=>L3.msg(d))};s.onerror=()=>say({err:1});document.head.append(s)}
'''.replace('%LV',LV)+h[j:]
r('function heroStart(){z3Mode();if(lite())return film();FLM?.pause();if(z3W||window.Z3?.start())return;','function heroStart(){z3Mode();if(WEB)return l3go();if(z3W||window.Z3?.start())return;')
r('function heroStop(){FLM?.pause();window.Z3?.stop();','function heroStop(){lTog();window.Z3?.stop();')
# siniflar: sahne her durumda yeni cizici
i=h.index('function z3Mode(){');j=h.index('\n',i)
h=h[:i]+'''function z3Mode(){const b=document.body.classList;if(!WEB)return;b.add("z3","lt");b.toggle("cls",classic());b.toggle("wd",innerWidth>=760);b.toggle("pch",!!U.ch);if(lite()){b.remove("z3w");return}if(!z3on){let ok=false;try{const g=document.createElement("canvas").getContext("webgl2");ok=!!g;g?.getExtension("WEBGL_lose_context")?.loseContext()}catch{}if(ok){z3W=true;b.add("z3w");setTimeout(z3Load,2500)}else z3on=true}}'''+h[j:]
r('if(t==="home"&&!lite()){cancelAnimationFrame(HERO.raf);heroStart()}const L=','const L=')
r('if(lgT||calm)return;const go=i=>','lgT=1;return;const go=i=>')
r('function logoRun(){if(lite())return logoLt();','function logoRun(){if(WEB)return classic()?logoLt():undefined;')
r('window.z3Fail=()=>{if(!z3W)return;z3W=false;document.body.classList.remove("z3w","pst");const t=TABS.find(t=>!$(t).hidden);if(t==="home")home();else if(t)arts($(t))};','window.z3Fail=()=>{if(!z3W)return;z3W=false;document.body.classList.remove("z3w","pst");const t=TABS.find(t=>!$(t).hidden);if(t)arts($(t))};')
i=h.index('for(const n of["f"+c+t');j=h.index('</script>',i)
SV=re.search(r'a"\+c\+"-net\.webp\?v=(\w+)',h[i:j])[1]
h=h[:i]+f'for(const n of["g"+c+t+".webp?v={LV}","lg.webp?v={LV}","a"+c+"-net.webp?v={SV}","a"+c+"-ai.webp?v={SV}"])new Image().src=n;for(const n of["l3a.bin","l3b"+(+!!(JSON.parse(localStorage.getItem("zemin-1"))||{{}}).ch)+".bin"])fetch(n+"?v={LV}").catch(()=>{{}})}}catch{{}}'+h[j:]
# bicim
i=h.index('#flm{position:absolute');j=h.index('#apkn{display:flex!important',i)
h=h[:i]+'''#hl3{position:absolute;z-index:-1;left:0;top:0;width:100%;height:100%;opacity:0;transition:opacity .3s;pointer-events:none}.l3 #hl3{opacity:1}.lt #demo,.lt #demo3{display:none}.lt #hero{background:#14171d center/auto 100% no-repeat!important}.lt #logo span{opacity:0!important;box-shadow:none!important;background-color:#0000!important}.lt.cls:not(.l3) #logo span{opacity:1!important}.l3 #logo span{transition:opacity 0s .3s}.lt.cls #logo span{background-image:url(lg.webp?v=@LV@)!important;background-size:1800% 100%!important;border-radius:7px;box-shadow:0 9px 12px -3px #000a!important}.lt #logo span>*{visibility:hidden}.lt.cls:not(.wd) #hero{background-image:url(g0s.webp?v=@LV@)!important}.lt.cls.pch:not(.wd) #hero{background-image:url(g1s.webp?v=@LV@)!important}@media(min-height:685px){.lt.cls:not(.wd) #hero{background-image:url(g0t.webp?v=@LV@)!important}.lt.cls.pch:not(.wd) #hero{background-image:url(g1t.webp?v=@LV@)!important}}
'''.replace('@LV@',LV)+h[j:]
r('lite=()=>WEB&&innerWidth<560&&classic()','lite=()=>WEB&&innerWidth<560')
r('if(!WEB||!w||!classic())return false;','if(!WEB||!w||!classic()&&!lite())return false;')
r('#hl3{position:absolute;','@media(min-width:760px) and (max-width:1020px){#cards .dl1 .art{width:140px!important;height:140px!important;margin:0!important;flex:none}#cards .dl1{gap:12px}#cards .dl1 b{font-size:20px;font-stretch:100%}#cards .dl1 em{font-size:15px;white-space:nowrap}}#hl3{position:absolute;')
open('page.html','w').write(h)
