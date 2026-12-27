import hashlib,glob,os
S='/home/claude/pwa/site/';FV=hashlib.sha1(b''.join(open(f,'rb').read() for f in sorted(glob.glob(S+'f[01]?.*')+glob.glob(S+'lg.webp')))).hexdigest()[:8]
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,b)
# ---- telefon ve klasik takim: 3B hic yuklenmez; ana sahne onceden cizilmis film, resimler hazir
i=h.index('function sttc(e){');j=h.index('const artOne=',i)
h=h[:i]+'''function pic(e,n,f){const w=e.clientWidth,h=e.clientHeight;if(!WEB||!w||!classic())return false;let i=SIM.get(n);if(!i){i=new Image;i.decoding="async";i.src=`${n}.webp?v=${SV0}`;SIM.set(n,i)}if(i.bad)return false;e.dataset.pic=n;
 const d=()=>{const c=cvs(e,w,h),W=f?Math.max(w,h*i.width/i.height):Math.min(w,h*1.613),H=W*i.height/i.width;c.imageSmoothingQuality="high";c.drawImage(i,(w-W)/2,(h-H)/2,W,H)};if(i.complete&&i.width)d();else{i.addEventListener("load",()=>e.isConnected&&e.dataset.pic===n&&d(),{once:true});i.addEventListener("error",()=>{i.bad=1;if(e.isConnected&&e.dataset.art)artOne(e)},{once:true})}return true}
const classic=()=>(U.sb||"b0")==="b0"&&(U.sp||"p0")==="p0",lite=()=>WEB&&innerWidth<760&&classic(),chV=()=>U.ch?1:0;
function sttc(e){const n=e.dataset.art,f=e.classList.contains("full"),w=e.clientWidth,h=e.clientHeight;if(n==="day")return pic(e,`d${chV()}-${dI()}`);if(!SN.test(n)||f&&!(Math.abs(w/h/SA[n]-1)<.3)||!f&&SA[n]&&n!=="ed")return false;return pic(e,`a${chV()}-${n}`,f)}
/* 3B çizici yalnızca gerektiğinde iner */
let z3on=false;function z3Load(){if(z3on||!WEB||!window.Z3SRC)return;z3on=true;const s=document.createElement("script");s.async=true;s.src=window.Z3SRC;s.onerror=()=>z3Fail();document.head.append(s);setTimeout(()=>{if(!window.Z3)z3Fail()},12000)}
function z3Mode(){const l=lite(),b=document.body.classList;b.toggle("lt",l);if(l){b.add("z3");b.remove("z3w","pst");return}if(!z3on&&WEB){let ok=false;try{const g=document.createElement("canvas").getContext("webgl2");ok=!!g;g?.getExtension("WEBGL_lose_context")?.loseContext()}catch{}b.remove("z3");if(ok){z3W=true;b.add("z3w");z3Load()}else z3on=true}}
/* ana sahne filmi */
let FLM=null,flO=null;function film(){const H=$("hero"),k=`f${chV()}${H.clientHeight>397?"t":"s"}`;window.Z3?.stop();if(!FLM){const v=FLM=document.createElement("video");v.id="flm";v.muted=v.loop=v.playsInline=true;v.setAttribute("muted","");v.setAttribute("playsinline","");v.setAttribute("aria-hidden","true");v.disableRemotePlayback=true;v.preload="auto";H.prepend(v);flO=new IntersectionObserver(E=>{for(const x of E)x.isIntersecting?flP():v.pause()});flO.observe(v)}
 if(FLM.dataset.k!==k){FLM.dataset.k=k;FLM.poster=`${k}.webp?v=%FV`;if(!calm)FLM.src=`${k}.mp4?v=%FV`}flP()}
function flP(){if(!FLM||calm||$("home").hidden||!lite())return;FLM.play()?.catch(()=>addEventListener("pointerdown",()=>flP(),{once:true}))}
'''.replace('%FV',FV)+h[j:]
r('const dZ=()=>BANK[DAY0+day()*7%(BANK.length-DAY0)],','const dI=()=>DAY0+day()*7%(BANK.length-DAY0),dZ=()=>BANK[dI()],')
r('const nodeArt=(e,k,o)=>{e.style.opacity=o.al??1;','const nodeArt=(e,k,o)=>{e.style.opacity=o.al??1;if(pic(e,`n${chV()}-${o.gate?"g"+o.l:k+(o.now?"1":"0")}`))return;')
r('gate:s.contains("gt"),c:','gate:s.contains("gt"),l,c:')
r('if(!window.Z3?.set(e,e.dataset.set)){','if(!pic(e,`s${chV()}-${e.dataset.set}`)&&!window.Z3?.set(e,e.dataset.set)){')
r('function heroStart(){if(z3W||window.Z3?.start())return;','function heroStart(){z3Mode();if(lite())return film();FLM?.pause();if(z3W||window.Z3?.start())return;')
r('function heroStop(){window.Z3?.stop();','function heroStop(){FLM?.pause();window.Z3?.stop();')
i=h.index('let z3W=!!window.ZEMIN_APK&&');j=h.index('document.body.classList.toggle("pch"',i)
h=h[:i]+'let z3W=false;'+h[j:]
r('else if(t)arts($(t))};setTimeout(()=>{if(!window.Z3)z3Fail()},9000);','else if(t)arts($(t))};')
r('if(t==="home"){cancelAnimationFrame(HERO.raf);heroStart()}const L=','if(t==="home"&&!lite()){cancelAnimationFrame(HERO.raf);heroStart()}const L=')
# acilista once bicim, sonra her sey
r('dress();const back=TAB()==="1";boss();show("home");','dress();z3Mode();const back=TAB()==="1";boss();show("home");')
# logo: hazir yuzler, yalnizca dondurme
r('function logoRun(){if(lgT||calm||z3W||window.Z3?.live())return;','''const LG0=[0,1,2,0,1];function lgF(e,i,k,s){e.style.backgroundPosition=`${(s?15+k:k*5+i)/17*100}% 0`}
function logoLt(){const L=[...$("logo").children],K=LG0.slice();L.forEach((e,i)=>{if(!e.dataset.k){e.dataset.k=K[i];lgF(e,i,K[i],0)}});if(lgT||calm)return;const go=i=>{const e=L[i],k=(+e.dataset.k+1)%3,t=(f,d)=>{e.animate([{transform:"perspective(420px) rotateX(0)"},{transform:"perspective(420px) rotateX(-88deg)"}],{duration:130,easing:"ease-in"}).onfinish=()=>{f();e.animate([{transform:"perspective(420px) rotateX(88deg)"},{transform:"perspective(420px) rotateX(0)"}],{duration:170,easing:"ease-out"})}};t(()=>{e.dataset.k=k;lgF(e,i,k,1)});setTimeout(()=>t(()=>lgF(e,i,k,0)),760)};
 lgT=setTimeout(function f(){if($("home").hidden||!lite()){lgT=0;return}if(!document.hidden&&scrollY<200){lgI=(Math.max(0,lgI)+2)%5;go(lgI)}lgT=setTimeout(f,(f.n=((f.n||0)+1)%3)?450:4300)},2600)}
function logoRun(){if(lite())return logoLt();if(lgT||calm||z3W||window.Z3?.live())return;''')
# agir isler acilistan sonra
r('setTimeout(crowdJoin,700);setTimeout(accStart,900);','setTimeout(crowdJoin,1900);setTimeout(accStart,2400);')
# acilis resimlerini erkenden iste
i=h.index('<!--WEBHEAD--><script>');j=h.index('</script>',i)+9
h=h[:i]+'''<!--WEBHEAD--><script>try{const u=JSON.parse(localStorage.getItem("zemin-1"))||{},c=+!!u.ch,t=Math.max(360,Math.min(470,innerHeight*.58))>397?"t":"s";if(innerWidth<760&&(u.sb||"b0")==="b0"&&(u.sp||"p0")==="p0")for(const n of["f"+c+t+".webp?v=%s","lg.webp?v=%s","a"+c+"-net.webp?v=%s","a"+c+"-ai.webp?v=%s"])new Image().src=n}catch{}</script>'''%(FV,FV,'@SV@','@SV@')+h[j:]
import json;SV=json.load(open('poster2.json'))['v'];h=h.replace('@SV@',SV)
# ---- uygulama dosyasi: WebView download ozniteligini yok sayar, bagi tarayiciya ver
r('if(d.v>ZeminApp.version())$("apkn").hidden=false','if(d.v>ZeminApp.version()){const a=$("apkn");a.hidden=false;a.removeAttribute("download");a.onclick=()=>tip("Tarayıcı açılıyor. İnen dosyayı aç, üstüne kur")}')
r('<span>Uygulamanın yeni sürümü var</span><b>İndir</b>','<span><b>Uygulama dosyası yenilendi</b><small>İndirip bir kez üstüne kur, kayıtların durur</small></span><em>İndir</em>')
# ---- gecmis grafigi: neyin grafigi oldugu yazsin
r('g=`<div class="hg">${hch}<div><b>${R0}</b><small>${HC==="x"||!HC?"puan":`${tcN(HC)} puanın`}</small>','g=`<div class="hg"><h4>Bota karşı puanının değişimi</h4>${hch}<div><b>${R0}</b><small>${HC==="x"||!HC?"şimdiki puanın":`${tcN(HC)} puanın`}</small>')
r('stroke="#1d232b" stroke-width="3"/></svg></div>`}','stroke="#1d232b" stroke-width="3"/></svg><p><span>${V.length-1} maç önce <b>${V[0]}</b></span><span>şimdi <b>${R0}</b></span></p></div>`}')
r('</style>\n<nav id="tabs"','''#flm{position:absolute;z-index:-1;left:50%;top:0;height:100%;width:auto;min-width:100%;object-fit:cover;transform:translateX(-50%);pointer-events:none;background:#14171d}body:not(.lt) #flm{display:none}.lt #demo,.lt #demo3{display:none}.lt #logo span{opacity:1!important;background-image:url(lg.webp?v=@FV@)!important;background-size:1800% 100%!important;background-color:#0000!important;border-radius:7px;box-shadow:0 9px 12px -3px #000a}.lt #logo span>*{visibility:hidden}
#apkn{display:flex!important;align-items:center;gap:12px;border-radius:22px!important;padding:12px 12px 12px 18px!important;background:linear-gradient(110deg,#2b6078,#1d3442)!important;box-shadow:0 1px 0 #ffffff33 inset,0 10px 18px -8px #000c;text-decoration:none}#apkn[hidden]{display:none!important}#apkn span{flex:1}#apkn span b{display:block;font-size:16.5px}#apkn small{display:block;font-size:13.5px;font-weight:500;color:#c3d2d9;margin-top:2px}#apkn em{font-style:normal;font-weight:750;background:linear-gradient(#ffdc86,#e9a828);color:#2a1b02;border-radius:18px;padding:10px 18px}
.hg h4{margin:0 10px 9px;font-size:14.5px;font-weight:650;color:#dbe5e9}.hg p{display:flex;justify-content:space-between;margin:0;padding:7px 10px 11px;font-size:13px;color:#aebcc3;border-top:1px solid #ffffff14}.hg p b{color:#fff;font-weight:700}
</style>\n<nav id="tabs"'''.replace('@FV@',FV))
open('page.html','w').write(h)
