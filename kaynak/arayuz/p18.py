import re
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,b)
i=h.index('async function review(){');j=h.index('/* kazanma şansından kaybedilen paya göre sınıf */')
h=h[:i]+'@@INC@@'+h[j:]
r('function openRev(){',open('inc.js').read().replace('\\','\\')+'function openRev(){') if False else None
h=h.replace('@@INC@@','')
i=h.index('function openRev(){if(!G.rv)return;');h=h[:i]+open('inc.js').read()+h[i:]
# dogrulama: oynanan hamle disindaki en iyi hamle de denenir
r('const ok=new Set([a.m]);for(let t=0;t<4&&!ok.has(L[0][0])&&Math.abs(L[0][1])<MATE-100;t++){const x=L[0],','const ok=new Set([a.m]);for(let t=0;t<3;t++){const x=L.find(x=>x[0]!==a.m);if(!x||ok.has(x[0])||Math.abs(x[1])>MATE-101)break;const ')
r(' disabled>Maçı incele</button>','>Maçı incele</button>',2)
r('data-e="rev" disabled>İnceleniyor</button>','data-e="rev">Maçı incele</button>')
r('if(KEEPS())review();','rAuto();')
r('if(sh){if(!G.hist.length)return;watch()}review()}','if(sh){if(G.hist.length)watch()}else if(rOpen(m.rv,G.hist)){rFin();openRev()}}')
r('if(k==="rev")openRev();','if(k==="rev")review();')
r('if(G.mode!=="lesson")G.hist.push({s:s0,m,c:k&&[...k]});','if(G.mode!=="lesson"){G.hist.push({s:s0,m,c:k&&[...k]});if(duel())rNote(G.hist.at(-1))}')
# eslitlemede inceleme gitmez, cihazda kalir
r('canon=x=>JSON.stringify({P:x.P,','bare=m=>{if(!m.rv)return m;const{rv,...x}=m;return x},canon=x=>JSON.stringify({P:x.P.map(bare),')
r('const o=M.get(m.id);if(!o||!o.acc&&m.acc||!!o.acc===!!m.acc&&J(m)>J(o))M.set(m.id,m)}','const o=M.get(m.id),z=!o||!o.acc&&m.acc||!!o.acc===!!m.acc&&J(bare(m))>J(bare(o))?m:o,v=m.rv||o?.rv;M.set(m.id,v&&!z.rv?{...z,rv:v}:z)}')
r('<dialog id="ppl">','<dialog id="rvd" class="busy"><h2>Maç inceleniyor</h2><div id="rva" aria-hidden="true"><i></i><i></i><i></i></div><div class="rvb"><i id="rvp"></i></div><p id="rvt" class="note" role="status"></p><button id="rvx">Vazgeç</button></dialog>\n<dialog id="ppl">')
open('page.html','w').write(h)
