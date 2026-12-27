import os,json
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,b)
# acilis: hazir resimler hemen gorunur, 3B gelince ayni sahneden devam eder
r('document.body.classList.toggle("z3w",z3W);','document.body.classList.toggle("z3w",z3W);document.body.classList.toggle("pst",z3W);document.body.classList.toggle("pch",(()=>{try{return!!JSON.parse(localStorage.getItem("zemin-1")).ch}catch{return false}})());')
r('z3W=false;document.body.classList.remove("z3w");','z3W=false;document.body.classList.remove("z3w","pst");')
r('(function f(){const e=L.shift();if(!e)return;','(function f(){const e=L.shift();if(!e)return setTimeout(()=>document.body.classList.remove("pst"),700);')
# inceleme
r('if(!rv0)arts($("wrap"))','arts($("wrap"))')
r('$("note").innerHTML=h;graph(n);bar()}','$("note").innerHTML=h;const c=V?V.T:x.T;$("note").style.setProperty("--c",c?TY[c][2]:"#3f6f86");graph(n);bar()}')
i=h.index('function graph(n){');j=h.index('\nfunction acc(t)',i)
h=h[:i]+'''function graph(n){const e=$("gr");if(!e)return;const w=e.clientWidth||330,H=92,V=evs(),k=V.length-1,X=i=>14+i/k*(w-28),Y=p=>80-p*.68,L=V.map((p,i)=>`${X(i).toFixed(1)} ${Y(p).toFixed(1)}`).join("L");e.setAttribute("viewBox",`0 0 ${w} ${H}`);
 e.innerHTML=`<defs><linearGradient id="gg" x2="0" y2="1"><stop offset="0" stop-color="#f0b93a" stop-opacity=".55"/><stop offset="1" stop-color="#f0b93a" stop-opacity=".04"/></linearGradient></defs><path d="M14 ${H}L${L}L${w-14} ${H}z" fill="url(#gg)"/><path d="M14 46H${w-14}" stroke="#ffffff38" stroke-dasharray="3 6"/><path d="M${X(n)} 6V${H}" stroke="#ffffff70" stroke-width="2"/><path d="M${L}" fill="none" stroke="#ffd36b" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>`+G.hist.map((h,i)=>{const T=G.rv.T[i],K=KEY2.includes(T)||T==="ina",o=i+1===n;return K||o?`<circle cx="${X(i+1)}" cy="${Y(V[i+1])}" r="${o?7.5:5}" fill="${TY[T][2]}" stroke="${o?"#fff":"#1d232b"}" stroke-width="2"/>`:""}).join("")}'''+h[j:]
i=h.index('<div id="cnt"><b>');j=h.index('<div class="inl">${G.shared?',i)
h=h[:i]+'''<div id="cn2"><div class="ac">${[a,b].map(t=>`<div><i class="hr" style="--p:${+acc(t)||0}"><b>${acc(t)==="–"?"–":"%"+acc(t)}</b></i><span>${esc(who(t))}</span></div>`).join("<small>isabet</small>")}</div>${Object.keys(TY).filter(T=>c(a,T)+c(b,T)).map(T=>`<div class="rw3">${num(a,T)}<span>${mark(T)}${TY[T][1]}</span>${num(b,T)}</div>`).join("")}</div>
 '''+h[j:]
r("Math.round((e.clientX-r.left-8)/(r.width-16)","Math.round((e.clientX-r.left-14)/(r.width-28)")
r('">Sonuç ekranı</button>','">Sonuç</button>')
css=open('stil7.css').read()
if os.path.exists('poster.json'):
    P=json.load(open('poster.json'))
    for v,s in(('0','.pst'),('1','.pst.pch')):
        for k,u in P[v].items():
            q='#hero::before' if k=='hero' else f'#logo span:nth-child({k[1:]})' if k[0]=='l' and k[1:].isdigit() else f'[data-art="{k}"]'
            if k=='herot':css+=f'@media(min-height:710px){{{s} #hero::before{{background-image:url({u})}}}}';continue
            css+=f'{s} {q}{{background-image:url({u})}}'
r('</style>\n<nav id="tabs"',css+'</style>\n<nav id="tabs"')
open('page.html','w').write(h)
