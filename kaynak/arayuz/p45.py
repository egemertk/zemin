# botlar 200-2500, seri ödülü, yeni fiyatlar, ilk 5 maçta sıradaki kare işareti
import re
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:100]);h=h.replace(a,b)
# yeni ölçek: eski bot puanları bir kez çevrilir, ayrı alanda durur
r('rOf=k=>U.rs?.[k]??U.r,','cvR=(()=>{const A=[100,500,660,980,1360,1680,2020,2150,3000],B=[100,300,600,1050,1500,1850,2150,2500,3000];return v=>{v=Math.max(100,Math.min(3000,v));let i=1;while(v>A[i])i++;return Math.round(B[i-1]+(v-A[i-1])/(A[i]-A[i-1])*(B[i]-B[i-1]))}})(),nzR=U=>{if(!U.rz||U.rb===undefined){const o=Array.isArray(U.rs)?Object.fromEntries(U.rs.filter(Array.isArray)):U.rs||{};U.rz=Object.fromEntries(Object.entries(o).filter(([,v])=>Number.isFinite(v)).map(([k,v])=>[k,cvR(v)]));U.rb=U.g?cvR(Number.isFinite(U.r)?U.r:520):300}return U},rOf=k=>U.rz?.[k]??U.rb??300,')
r('U.rs={...U.rs,[k]:r1+d}','U.rz={...U.rz,[k]:r1+d}')
r('U.tcv=1;dress();','U.tcv=1;nzR(U);dress();')
r('const UK=["rs",','const UK=["rb","rz",');r('k==="rs"||k==="gs"?','k==="rz"||k==="gs"?')
r('function merge(a,b){','function merge(a,b){a={P:a.P,U:nzR({...a.U})};b={P:b.P,U:nzR({...b.U})};')
r('RS={...num(y.U.rs),...num(x.U.rs)}','RS={...num(y.U.rz),...num(x.U.rz)}');r('XR=num(x.U.rs)','XR=num(x.U.rz)')
r('U:{...u,...O,rs:num(RS),','U:{...u,...O,rb:n(x,"rb")||300,pn:[...new Set([...(Array.isArray(a.U.pn)?a.U.pn:[]),...(Array.isArray(b.U.pn)?b.U.pn:[])])].filter(k=>/^[bpk]\\d$/.test(k)).sort(),rz:num(RS),')
r('"ot","jw"],','"ot","jw","pn"],')
r('sp:"",rs:{},','sp:"",rs:{},rz:{},rb:300,pn:[],sk:0,skd:null,')
r('rOf(qtc())','orN()',2);h=h.replace('p.r:rOf(qt);','p.r:orN();').replace('(p.presence.r??rOf(qt))-rOf(qt)','(p.presence.r??orN())-orN()').replace('r:rOf(qt)}','r:orN()}').replace('Math.abs(o-rOf(qt))','Math.abs(o-orN())')
assert 'rOf(qt' not in h
# fiyatlar: eskiden alınanlar eski fiyattan sayılır
for a,b in(('"Gece","b",400','"Gece","b",500'),('"Taş ocağı","b",600','"Taş ocağı","b",900'),('"Yeşim ve bordo","p",500','"Yeşim ve bordo","p",800'),('"Kendi renklerin","b",1000','"Kendi renklerin","b",2000'),('"Kendi renklerin","p",1000','"Kendi renklerin","p",2000'),('"Mücevherli taç","k",400','"Mücevherli taç","k",600')):r(a,b)
r('jeton=()=>vip()?9999:Math.max(0,jEarn()-owned().reduce((a,k)=>a+SETS[k][2],0))','OLDP={b3:400,b4:600,p2:500,b9:1000,p9:1000,k3:400},paid=k=>(U.pn||[]).includes(k)?SETS[k][2]:OLDP[k]??SETS[k][2],jeton=()=>vip()?9999:Math.max(0,jEarn()-owned().reduce((a,k)=>a+paid(k),0))')
r('U.own=[...(U.own||[]),k].sort();','U.own=[...(U.own||[]),k].sort();U.pn=[...new Set([...(U.pn||[]),k])].sort();',2)
# jeton ve seri
i=h.index('function onCoin(w,y){');j=h.index('\n',i)
h=h[:i]+'''let SKT="";function onCoin(w,y){SKT="";if(G.gate!==undefined)return 0;const ai=G.mode==="ai",el=ai?G.rated&&G.rnd&&ELO[G.lv]>=rOf(G.tc?.k||"0")-150-Math.max(0,G.dr||0):G.mode==="net"&&!!G.net.cfg?.rd&&(y==="mat"||G.hist.length>=10);if(!el){if(ai&&w===G.me&&G.rated&&G.rnd)SKT=" Bu seviye artık sana kolay, jeton vermiyor.";return 0}if(w!==G.me){U.sk=0;return 0}if(ai&&y!=="mat")return 0;
 U.sk=(U.sk||0)+1;let n=jDay()<10?1:0;const D=U.skd?.d===day()?{...U.skd}:{d:day()};if(U.sk===3&&!D.a){D.a=1;n+=5;SKT=" Art arda 3 galibiyet, +5 jeton!"}if(U.sk===5&&!D.b){D.b=1;n+=10;SKT=" Art arda 5 galibiyet, +10 jeton!"}if(!SKT&&U.sk<5)SKT=U.sk<3&&!D.a?` Seri ${U.sk}/3.`:U.sk>=3&&!D.b?` Seri ${U.sk}/5.`:"";U.skd=D;if(U.sk>=5)U.sk=0;U.jw=(U.jw||0)+n;G.jt=n;return n}'''+h[j:]
r('if(duel())jw=onCoin(w,why2);','if(duel()){jw=onCoin(w,why2);x+=SKT}')
r('G.jt?{jt:1}:{}','G.jt?{jt:G.jt}:{}');r('U.jw--;G.jt=0;','U.jw-=G.jt;U.sk=0;G.jt=0;');r('G===g&&pay(1,e)','G===g&&pay(jw,e)')
r('jq.P.filter(m=>okM(m)&&m.jt&&!jh.has(m.id)&&m.at>jf).length','jq.P.filter(m=>okM(m)&&m.jt&&!jh.has(m.id)&&m.at>jf).reduce((t,m)=>t+(+m.jt||0),0)')
# sonraki seviye
r('<button data-e="opt">Ayarları değiştir</button>`}<button data-e="watch">','${G.mode==="ai"&&w===G.me&&G.lv<6?`<button data-e="nlv">Seviye ${G.lv+2} ile oyna</button>`:`<button data-e="opt">Ayarları değiştir</button>`}`}<button data-e="watch">')
r('if(k==="same")begin(G.code);','if(k==="same")begin(G.code);if(k==="nlv"){U.cfg.lv=String(G.lv+1);U.cfg.map="r";begin()}')
# ilk 5 maçta işaret
r('nx:U.nx||!!G.adv&&!G.quiz,','nx:nxOn()||!!G.adv&&!G.quiz,');r('+!!U.nx)','+nxOn())')
r('let fxR=0;function draw(a){','const nxOn=()=>U.nx!==undefined?!!U.nx:(U.g||0)+(U.og||0)<5&&KEEP.includes(G?.mode||"ai");let fxR=0;function draw(a){')
r('if(o.nx)t+=`<g transform="translate(18.500 -18.500)">','if(o.nx)t+=`<g transform="translate(18.500 -18.500)${o.nxs?" translate(2 -2) scale(.78)":""}" ${o.nxs?\'opacity=".72"\':""}>')
r('nx:nxOn()||','nxs:U.nx===undefined&&!G.adv,nx:nxOn()||')
r('Bulmacalardan kazandığın jetonlarla aç','Kazandığın jetonlarla aç')
r('#chq{flex-wrap:wrap;','@media(min-width:900px){.done #game:not(.rv) #mvl{height:clamp(120px,calc(100svh - 506px),430px)}}#wait small{white-space:normal!important}#chq{flex-wrap:wrap;')
open('page.html','w').write(h)
