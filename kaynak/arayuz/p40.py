# kart resimleri hep hazir, kendi rengini sec, acilis animasyonu bastan akar, tema rengi ilk andan
import hashlib,glob,re
S='/home/claude/pwa/site/'
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]);h=h.replace(a,b)
V=hashlib.sha1(b''.join(open(f,'rb').read() for f in sorted(glob.glob(S+'[asnd][01]-*.webp')))).hexdigest()[:8]
o=re.search(r'SV0="(\w+)"',h)[1];h=h.replace(o,V)
r('lite=()=>WEB&&innerWidth<560','lite=()=>WEB')
r('if(!SN.test(n)||f&&!(Math.abs(w/h/SA[n]-1)<.3)||!f&&SA[n]&&n!=="ed")return false;return pic(e,`a${chV()}-${n}`,f)','if(!SN.test(n)||!f&&SA[n]&&n!=="ed")return false;return pic(e,`a${chV()}-${n}${f&&w/h>SA[n]*1.3?"w":""}`,f)')
# acilista ekran genisligine gore dogru kart resmi onden iner
a=h.index('"a"+c+"-net.webp?v=');b=h.index(']',a)
h=h[:a]+f'...["net","ai"].map(k=>"a"+c+"-"+k+(innerWidth>=760?"w":"")+".webp?v={V}")'+h[b:]
# acilis animasyonu
r('else if(t>200&&(document.body.classList.contains("l3")&&im0()||lBad>2)||t>1100){e.classList.add("run");rt=1}','else rt=t;')
r('/* ağır hazırlık bitene kadar kareler durur, sonra kesintisiz oynar */','')
r('#spl:not(.run) *{animation-play-state:paused!important}','')
r('rt%800<130','SIM.size>1')
r('document.getElementById("spl").remove()}catch{}</script>','document.getElementById("spl").remove();else for(const[i,c]of JSON.parse(localStorage.getItem("zemin-k")||"[]").entries())if(/^#[0-9a-f]{6}$/.test(c))document.documentElement.style.setProperty("--k"+i,c)}catch{}</script>')
# profil dugmesi resmi
r('<canvas data-art="ed" class="art" aria-hidden="true"></canvas><span><b>Zemin ve taş takımları</b>','<canvas data-set="p1" class="art" aria-hidden="true"></canvas><span><b>Zemin ve taş takımları</b>')
r('function meTab(){setTimeout(()=>arts($("me")),0);','function meTab(){setTimeout(()=>{arts($("me"));setPic($("shp").querySelector("canvas"),(U.sp&&U.sp!=="p0"?U.sp:U.sb&&U.sb!=="b0"?U.sb:"b3"))},0);')
# kendi rengin
r(' k0:["Klasik","k",0]',' b9:["Kendi renklerin","b",1000,["#3a7d8c","#d08a3c","#a8486a"]],p9:["Kendi renklerin","p",1000,[["#f1e7d2","#fffaf0","#bdb096","#2a2c31"],["#2a2c31","#4a4e56","#101114","#f4eddd"]]],\n k0:["Klasik","k",0]')
i=h.index(' const c0=[...ICOL],p0=[...PCS];for(const e of $("shb")');j=h.index('\n',i)
h=h[:i]+''' for(const e of $("shb").querySelectorAll("canvas[data-set]"))setPic(e,e.dataset.set);cusUI()}
function setPic(e,k){const s=SETS[k],w=e.clientWidth,h=e.clientHeight;if(!w||!s)return;e.dataset.pic="";if(k[1]!=="9"&&pic(e,`s${chV()}-${k}`))return;const c0=ICOL,p0=[...PCS],c=cvs(e,w,h),a=Math.min(w*.2,h*.31);if(s[1]==="b")ICOL=s[3].map(x=>hsl(x,1.5));else{PCS[0]=s[3][0];PCS[1]=s[3][1]}block(c,w/2,h*.5-a*.5,a,1);block(c,w/2-a,h*.5,a,0);block(c,w/2+a,h*.5,a,2);block(c,w/2,h*.5+a*.5,a,0);pawn(c,w/2-a,h*.49,a,1,0);pawn(c,w/2+a,h*.49,a,-1,2);ICOL=c0;PCS[0]=p0[0];PCS[1]=p0[1]}
/* ---- kendi rengin: üç kare ya da iki taş rengi, her biri üç kaydırıcıyla ---- */
const CUS={b:["Kale karesi","Fil karesi","At karesi"],p:["Beyazın taşı","Siyahın taşı"]},CD={b:[[190,42,39],[32,60,52],[339,40,47]],p:[[41,52,88],[223,8,18]]},LIM={b:[24,58],p:[8,92]};let cui={b:0,p:0};
const h2x=([H,S,L])=>{S/=100;L/=100;const f=n=>{const k=(n+H/30)%12,v=L-S*Math.min(L,1-L)*Math.max(-1,Math.min(k-3,9-k,1));return Math.round(v*255).toString(16).padStart(2,"0")};return"#"+f(0)+f(8)+f(4)};
const cusV=t=>CD[t].map((d,i)=>{const x=U.cc?.[t]?.[i];return Array.isArray(x)&&x.length===3&&x.every(Number.isFinite)?[Math.min(360,Math.max(0,x[0])),Math.min(100,Math.max(0,x[1])),Math.min(LIM[t][1],Math.max(LIM[t][0],x[2]))]:d});
function cusSet(){SETS.b9[3]=cusV("b").map(h2x);SETS.p9[3]=cusV("p").map(([H,S,L])=>[h2x([H,S,L]),h2x([H,S,Math.min(97,L+(L<40?14:8))]),h2x([H,S,Math.max(3,L*.66)]),L>52?h2x([H,Math.min(S,40),13]):"#f4eddd"])}
function cusUI(){for(const t of["b","p"]){const o=(t==="b"?U.sb:U.sp)===t+"9",g=$("shb").querySelector(`[data-k="${t}9"]`)?.parentNode;if(!g||!o||!owned().includes(t+"9"))continue;const d=document.createElement("div");d.className="cus";d.dataset.t=t;g.after(d);cusDraw(d)}}
function cusDraw(d){const t=d.dataset.t,V=cusV(t),i=Math.min(cui[t],V.length-1),v=V[i],[lo,hi]=LIM[t],G=[`linear-gradient(90deg,${[0,60,120,180,240,300,360].map(x=>h2x([x,70,50])).join()})`,`linear-gradient(90deg,${h2x([v[0],0,v[2]])},${h2x([v[0],100,v[2]])})`,`linear-gradient(90deg,${h2x([v[0],v[1],lo])},${h2x([v[0],v[1],hi])})`];
 if(!d.firstChild)d.innerHTML=`<div class="cch">${CUS[t].map((n,k)=>`<button data-ci="${k}"><i></i>${n}</button>`).join("")}</div>${["Renk","Canlılık","Parlaklık"].map((n,k)=>`<label>${n}<input type="range" data-cr="${k}" min="${k===2?lo:0}" max="${[360,100,hi][k]}"></label>`).join("")}<p class="note"></p>`;
 d.querySelectorAll("[data-ci]").forEach((b,k)=>{b.setAttribute("aria-pressed",k===i);b.firstChild.style.background=h2x(V[k])});d.querySelectorAll("input").forEach((e,k)=>{if(document.activeElement!==e||+e.value!==Math.round(v[k]))e.value=v[k];e.style.setProperty("--g",G[k])});
 const rgb=V.map(x=>h2x(x)).map(x=>[1,3,5].map(k=>parseInt(x.slice(k,k+2),16))),near=rgb.some((a,x)=>rgb.some((b,y)=>y>x&&Math.hypot((a[0]-b[0])*.55,(a[1]-b[1])*.8,(a[2]-b[2])*.45)<(t==="b"?26:55)));d.querySelector("p").textContent=near?(t==="b"?"İki kare rengi birbirine çok yakın. Oyunda karışabilir.":"Taş renkleri birbirine çok yakın. Oyunda karışabilir."):"";d.querySelector("p").hidden=!near}
let cusT=0;function cusIn(e){const d=e.target.closest(".cus");if(!d||e.target.dataset.cr===undefined)return;const t=d.dataset.t,V=cusV(t).map(x=>[...x]);V[cui[t]][+e.target.dataset.cr]=+e.target.value;U.cc={...U.cc,[t]:V};cusSet();dress();cusDraw(d);const c=$("shb").querySelector(`canvas[data-set="${t}9"]`);if(c)setPic(c,t+"9");clearTimeout(cusT);cusT=setTimeout(save,300)}
$("shb").addEventListener("input",cusIn);$("shb").addEventListener("click",e=>{const b=e.target.closest("[data-ci]");if(!b)return;const d=b.closest(".cus");cui[d.dataset.t]=+b.dataset.ci;cusDraw(d)});'''+h[j:]
r('function dress(b=U.sb,p=U.sp){','function dress(b=U.sb,p=U.sp){cusSet();try{localStorage.setItem("zemin-k",JSON.stringify((SETS[b]?.[1]==="b"?SETS[b]:SETS.b0)[3]))}catch{}')
r('.shg [data-no]{opacity:.62}','''.shg [data-no]{opacity:.62}.shg button:last-child:nth-child(odd){grid-column:auto}.cus{display:grid;gap:12px;margin-top:10px;padding:13px;border-radius:18px;background:#1c2128}.cch{display:flex;gap:7px}.cch button{flex:1;display:grid;justify-items:center;gap:6px;padding:9px 2px 8px;font-size:13px;font-weight:600;border-radius:14px;border:2px solid transparent;background:#2a313b}.cch button[aria-pressed=true]{border-color:var(--gold)}.cch i{width:30px;height:30px;border-radius:9px;box-shadow:0 1px 0 #ffffff40 inset,0 3px 6px #0007}.cus label{display:grid;grid-template-columns:76px 1fr;align-items:center;font-size:14px;color:var(--dim)}.cus input[type=range]{-webkit-appearance:none;appearance:none;width:100%;min-height:34px;padding:0;margin:0;border:0;background:none;touch-action:pan-y}.cus input::-webkit-slider-runnable-track{height:14px;border-radius:7px;background:var(--g);box-shadow:0 1px 3px #0009 inset}.cus input::-moz-range-track{height:14px;border-radius:7px;background:var(--g)}.cus input::-webkit-slider-thumb{-webkit-appearance:none;width:26px;height:26px;margin-top:-6px;border-radius:50%;background:#fff;border:3px solid #14171d;box-shadow:0 2px 6px #000a}.cus input::-moz-range-thumb{width:22px;height:22px;border-radius:50%;background:#fff;border:3px solid #14171d}''')
open('page.html','w').write(h)
