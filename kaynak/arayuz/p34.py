import json,random
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,b)
D=json.load(open('ders.json'))
T=json.load(open('konu.json'))
# yeni konular 7. sıradan başlar; eski ilerleme (U.av) aynen kalır
def one(k,x):
    pos,acc=x[0],x[1]
    return [pos,acc,None,1 if k[0]!='m' else (3 if k[:2]=='m3' else 0)]
add=[[one(t['k'],x) for x in D[t['k']]] for t in T]
i=h.index('const ADT=[[');j=h.index('];\n',i)
h=h[:i]+'ADV.push(...'+json.dumps(add,separators=(',',':'))+');\n'+h[i:j]+',\n'+',\n'.join(json.dumps([t['t'],t['g'],t['d']],ensure_ascii=False) for t in T)+h[j:]
i=h.index('const ABR=[');j=h.index('],BBR=',i)
h=h[:j]+','+','.join(json.dumps(t['s'],ensure_ascii=False) for t in T)+h[j:]
r('const advN=c=>','''const LVS=[["Başlangıç","Taşlar nasıl gider, ne zaman alınır","#4d9a3c",["b0","b1","b2","b3",0,7,8,9,10]],["Orta","Zemini planına kat","#2f7f9f",[1,2,11,12,13]],["İleri","Rakibin hamlesini de hesapla","#b9791a",[3,4,5,14,15,16]],["Pro","Birkaç hamle sonrasını gör","#a03d5c",[17,18,19,20,21,6]]],JLVL=40;
const lsD=x=>typeof x==="string"?[U.les>+x[1]?1:0,1]:[avOf(x),advN(x)],lvD=l=>LVS[l][3].every(x=>{const[a,n]=lsD(x);return a>=n}),lvC=()=>LVS.filter((_,l)=>lvD(l)).length,nextL=x=>{for(let l=0;l<4;l++){const A=LVS[l][3],i=A.indexOf(x);if(i<0)continue;const R=[...A.slice(i+1),...LVS.slice(l+1).flatMap(y=>y[3])];return R.find(y=>{const[a,n]=lsD(y);return a<n&&typeof y==="number"})}};
const advN=c=>''')
r('+(U.dc||0)},vip=','+lvC()*JLVL+(U.dc||0)},vip=')
r('av:Array.from({length:7}','av:Array.from({length:40}')
# alıştırma türü: doğru hamleyi bul
r('const n=mateIn(s,1).length?1:2;puz0(','''const kd=ADV[c-1][i][3];if(kd===1)return puz0({k:i,adv:[c,i],s,n:1,sol:line,acc:line,text:`${T[1]}<br><b>En iyi hamleyi bul.</b> Beyaz sende.`},ttl);
 const n=kd===3?3:mateIn(s,1).length?1:2;puz0(''')
r('${n===1?"Tek hamlede":"İki hamlede"} mat.</b>${star','${n===1?"Tek hamlede":n===2?"İki hamlede":"Üç hamlede"} mat.</b>${star')
r('star:c<6?star:undefined','star:c<6&&star!==null?star:undefined');r('star!==undefined&&c<6?" Çerçeveli','star!=null&&c<6?" Çerçeveli')
r('async function puzzleMove(m,o){const id=run;','''/* yanlış hamlenin sonucu kısaca söylenir */
function whyBad(s,m){const c=cloneS(s);make(c,m);if(mateIn(c,1).length)return"Bu hamleden sonra siyah seni tek hamlede mat ediyor.";const L=legal(c).filter(x=>c.p[x&63]===1),fr=L.filter(x=>{const d=cloneS(c);make(d,x);return!hit(d,x&63,0)});if(fr.some(x=>(x&63)===(m&63)))return"Oynadığın taş orada korumasız, siyah onu bedavaya alır.";if(fr.length)return"Siyah başka bir taşını bedavaya alabiliyor.";return"Olur, ama daha iyisi var."}
function accMove(m,o){if(!G.acc.includes(m)){G.wrong=(G.wrong||0)+1;const w=whyBad(G.s,m);sel=-1;say=`${w} Tekrar dene.<br>${G.text}`;tone(180,120,.2,.2);buzz(40);return draw()}
 const s0=doMove(m),j0=jeton(),[c,i]=G.adv;tock(s0.p[m&63],.15);G.over=true;G.star=undefined;document.body.classList.add("done");advUp(c,i);$("ctl").hidden=true;say="";draw({m,s0,...o});$("say").hidden=true;tone(392,587,.14,.5,.3,"sine");const how=G.wrong?`${G.wrong} yanlış denemeden sonra buldun.`:G.helped?"İpucuyla buldun.":"İlk denemede buldun.",g=G;setTimeout(()=>{if(G!==g)return;const jw=jeton()-j0;endAdv(c,i,how,jw,1);pay(jw,$("end"));if(!calm)scrollTo({top:0,behavior:"smooth"})},480)}
async function puzzleMove(m,o){if(G.acc)return accMove(m,o);const id=run;''')
i=h.index('function endAdv(c,i,x,jw=0){');j=h.index('\n',i)
h=h[:i]+'''function endAdv(c,i,x,jw=0,q=0){const z=i+1>=advN(c),e=$("end"),nx=nextL(c),l=LVS.findIndex(y=>y[3].includes(c)),lz=z&&lvD(l);e.hidden=false;e.innerHTML=`${lz?`<h2>${LVS[l][0]} seviyesi bitti</h2><p>${ADT[c][2]}</p>`:z?`<h2>${ADT[c][0]} tamam</h2><p>${ADT[c][2]}</p>`:x?`<h2>${q?"Doğru":"Mat"}</h2><p>${x}</p>`:""}${z?"":`<i class="pips big">${Array.from({length:advN(c)},(_,k)=>`<i class="${k<=i?"on":""}"></i>`).join("")}</i>`}${won(jw)}<div class="btn"><button class="main" data-e="${z?nx!==undefined?"advc":"ai":"advn"}">${z?nx!==undefined?`Sonraki: ${ADT[nx][0]}`:"Bota karşı dene":"Devam"}</button><button data-e="menu">Derslere dön</button></div>`;arts(e)}'''+h[j:]
r('if(k==="advc")adv(G.adv[0]+1,0);','if(k==="advc"){const n=nextL(G.adv[0]);adv(n,avOf(n))}')
# ders bitince ilk mac yerine siradaki ders de secilebilsin
# ---- ekran
i=h.index('<div id="lnx"></div>');j=h.index('<h3>Başvuru</h3>',i)
h=h[:i]+'<div id="lhd"></div><div id="lnx"></div><div id="ltb" role="tablist" aria-label="Seviyeler"></div><div id="lvb"></div>'+h[j:]
r('<h2>Öğren</h2><b id="lpr"></b>','<h2>Öğren</h2><button class="jet"></button>')
i=h.index('function learn(){');j=h.index('/* ---- arkadaşlar:',i)
h=h[:i]+'''let LVT=-1;const lsT=x=>typeof x==="string"?[LES[+x[1]].t,BBR[+x[1]]]:[ADT[x][0],ABR[x]];
function learn(){const all=LVS.flatMap(l=>l[3]),nx=all.find(x=>{const[a,n]=lsD(x);return a<n}),S=LVS.map(l=>l[3].reduce((t,x)=>{const[a,n]=lsD(x);return[t[0]+a,t[1]+n]},[0,0])),ta=S.reduce((t,x)=>t+x[0],0),tn=S.reduce((t,x)=>t+x[1],0),cl=nx===undefined?3:LVS.findIndex(l=>l[3].includes(nx));if(LVT<0)LVT=cl;
 $("lhd").innerHTML=`<div class="hr" style="--p:${Math.round(ta/tn*100)}"><b>%${Math.round(ta/tn*100)}</b></div><span><small>Seviyen</small><b>${nx===undefined?"Zemin ustası":LVS[cl][0]}</b><small>${ta} / ${tn} alıştırma${nx===undefined?"":`, seviyenin bitmesine ${S[cl][1]-S[cl][0]} kaldı`}</small></span>`;$("lhd").style.setProperty("--c",LVS[cl][2]);
 if(nx===undefined)$("lnx").innerHTML="";else{const[t,s]=lsT(nx),[a,n]=lsD(nx),mi=typeof nx==="string"?"b-"+nx[1]:"a-"+nx;$("lnx").innerHTML=`<button data-l="${nx}" class="lb">${MINI[mi]?`<svg class="b" data-mini="${mi}" aria-hidden="true"></svg>`:`<canvas class="b" data-pos="${nx}" aria-hidden="true"></canvas>`}<span><small>${a?"Kaldığın yer":"Sıradaki dersin"}</small><b>${t}</b><small>${s}</small>${n>1?pips(a,n):""}<em class="cta">${a?"Devam et":"Başla"}</em></span></button>`}
 $("ltb").innerHTML=LVS.map((l,i)=>`<button role="tab" data-lv="${i}" aria-selected="${i===LVT}" class="${lvD(i)?"ok":""}" style="--c:${l[2]};--p:${Math.round(S[i][0]/S[i][1]*100)}"><b>${l[0]}</b><i><i></i></i></button>`).join("");lvl(nx);arts($("learn"));coins();minis($("learn"));const cv=$("lnx").querySelector("[data-pos]");if(cv)posPic(cv,ADV[nx-1][avOf(nx)][0])}
const pips=(a,n)=>`<i class="pips">${Array.from({length:n},(_,i)=>`<i class="${i<a?"on":""}"></i>`).join("")}</i>`;
function posPic(e,p){const s=decP(p),w=e.clientWidth,c=cvs(e,w,w),N=s.N,a=w/N;for(let i=0;i<N*N;i++){const x=i%N*a,y=(i/N|0)*a,v=s.p[i];c.fillStyle=COL[s.s[i]];c.fillRect(x+.5,y+.5,a-1,a-1);if(!v)continue;const K=Math.abs(v)===2;c.fillStyle=v>0?"#f6eddb":"#17181b";c.beginPath();c.arc(x+a/2,y+a/2,a*(K?.42:.35),0,7);c.fill();if(K){c.fillStyle="#f0b93a";c.beginPath();c.arc(x+a/2,y+a/2,a*.18,0,7);c.fill()}}}
function lvl(nx){const L=LVS[LVT],dn=lvD(LVT);$("lvb").style.setProperty("--c",L[2]);$("lvb").innerHTML=`<p class="lvp">${L[1]}${dn?"":`<em>${jtk}Bitirince +${JLVL}</em>`}</p>`+L[3].map((x,i)=>{const[t,s]=lsT(x),[a,n]=lsD(x),ok=a>=n;return`<button data-l="${x}" class="ls ${ok?"ok":x===nx?"now":""}"><canvas data-ln="${i%3}${x===nx?1:0}" aria-hidden="true"></canvas><span><b>${t}</b><small>${s}</small>${n>1&&!ok?pips(a,n):""}</span>${ok?'<svg class="tk" viewBox="0 0 24 24" role="img" aria-label="Tamamlandı"><path d="M5 12.500l4.500 4.500L19 7.500"/></svg>':x===nx?'<em class="go">Başla</em>':`<em class="nn">${n>1?`${a}/${n}`:""}</em>`}</button>`}).join("");
 for(const e of $("lvb").querySelectorAll("[data-ln]"))nodeArt(e,+e.dataset.ln[0],{now:e.dataset.ln[1]==="1"})}
const lGo=e=>{const v=e.target.closest("[data-lv]");if(v){LVT=+v.dataset.lv;const y=scrollY;learn();return scrollTo(0,y)}const b=e.target.closest("[data-l]");if(!b)return;const x=b.dataset.l;LVT=-1;if(x[0]==="b")lesson(+x[1]);else adv(+x,avOf(+x)>=advN(+x)?0:avOf(+x))};$("lnx").onclick=$("ltb").onclick=$("lvb").onclick=lGo;
'''+h[j:]
r('</style>\n<nav id="tabs"','''#learn .head .jet{margin-left:auto}#lhd{display:flex;align-items:center;gap:16px;padding:16px 18px;border-radius:26px;background:radial-gradient(130% 150% at 0 0,color-mix(in srgb,var(--c) 75%,#fff 6%),color-mix(in srgb,var(--c) 38%,#12161c) 55%,#1b2129);box-shadow:0 1px 0 #ffffff33 inset,0 14px 26px -12px #000c}#lhd .hr{width:76px;height:76px;flex:none;background:radial-gradient(circle,#1c2830 0 58%,#0000 59%),conic-gradient(#ffd36b calc(var(--p)*1%),#0b11166b 0)}#lhd .hr b{font-size:19px}#lhd span{display:grid;gap:2px}#lhd span b{font:800 25px/1.1 Archivo,sans-serif}#lhd small{font-size:14px;color:#e2eaed}
#lnx{margin-top:14px}#lnx .lb{border-radius:26px;margin:0}#lnx canvas.b{width:128px;height:128px;flex:none;border-radius:9px;box-shadow:0 0 0 4px #14171d}
#ltb{display:grid;grid-template-columns:repeat(4,1fr);gap:7px;margin:20px 0 4px;position:sticky;top:6px;z-index:4}#ltb button{padding:10px 4px 9px;border-radius:18px;min-height:54px;display:grid;gap:7px;justify-items:center;background:#20262f;box-shadow:0 1px 0 #ffffff1f inset,0 6px 12px -6px #000c;color:#c3cdd2}#ltb b{font-size:14.5px;font-weight:700}#ltb button>i{display:block;width:76%;height:6px;border-radius:3px;background:#0b111680;overflow:hidden}#ltb i i{display:block;height:100%;width:calc(var(--p)*1%);background:#ffd36b;border-radius:3px}#ltb [aria-selected=true]{background:linear-gradient(color-mix(in srgb,var(--c) 88%,#fff),color-mix(in srgb,var(--c) 78%,#000));color:#fff}#ltb .ok i i{background:#a9e08c}
#lvb{display:grid;gap:10px;margin-bottom:22px;position:relative}.lvp{display:flex;padding-right:6px;align-items:center;justify-content:space-between;gap:10px;margin:10px 4px 2px;font-size:15px;color:#c3cdd2}.lvp em{flex:none;font-style:normal;display:flex;align-items:center;gap:6px;font-weight:700;font-size:14px;color:#ffd36b;white-space:nowrap}
.ls{display:flex;align-items:center;gap:12px;text-align:left;padding:8px 14px 8px 8px;border-radius:24px;min-height:92px;background:linear-gradient(#262d37,#1d232b);box-shadow:0 1px 0 #ffffff1c inset,0 9px 16px -9px #000b}.ls canvas{width:78px;height:74px;flex:none;filter:drop-shadow(0 6px 5px #0007)}.ls>span{flex:1;min-width:0;display:block}.ls b{display:block;font-size:17px;font-weight:750;line-height:1.2}.ls small{display:block;font-size:14px;font-weight:500;color:#aebac1;line-height:1.3;margin-top:3px}.ls .pips{margin-top:8px}.ls.now{background:linear-gradient(100deg,color-mix(in srgb,var(--c) 85%,#fff 5%),color-mix(in srgb,var(--c) 45%,#161b22));box-shadow:0 0 0 2px #ffd36b,0 12px 22px -8px #000c}.ls.now small{color:#e9f0f2}.ls .tk{width:34px;height:34px;flex:none;border-radius:50%;background:#5da446;padding:7px;fill:none;stroke:#fff;stroke-width:3.400;stroke-linecap:round;stroke-linejoin:round;position:static}.ls.ok b{color:#dfe6e9}.ls .go{font-style:normal;font-weight:750;font-size:14.5px;padding:9px 14px;border-radius:17px;background:linear-gradient(#ffdc86,#e9a828);color:#2a1b02}.ls .nn{font-style:normal;font-size:14px;font-weight:650;color:#9aa7ae}.lvp .cn{width:20px;height:20px;margin:0}.pips.big{width:100%;margin:2px 0 14px}.pips.big i{height:9px}
</style>\n<nav id="tabs"''')
open('page.html','w').write(h)
