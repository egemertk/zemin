# mat gösteriminde taş inene kadar kalktığı karenin taşı; maç başında yabancı harita görünmez; 7x7 normal, 6x6 hızlı
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:110]);h=h.replace(a,b)
r('sl(P(i).firstElementChild,k,i,D1);','{const e=P(i).firstElementChild,t=e.innerHTML;if(!calm)e.innerHTML=disc(kv,kf);sl(e,k,i,D1);setTimeout(()=>{e.innerHTML=t},D1)}')
r('sl(H.firstElementChild,j,i,D2);await z(D2*.86);if(!ok())return;','const he=H.firstElementChild,ht=he.innerHTML;if(!calm)he.innerHTML=disc(s2.p[i],s1.s[j]);sl(he,j,i,D2);setTimeout(()=>{he.innerHTML=ht},D2);await z(D2*.86);if(!ok())return;')
# sıradaki harita önceden kurulur
r('async function begin(again){','''let NXT=null,nxB=0;function prep(){const c=U.cfg,N=+c.size;if(nxB===N||NXT?.N===N||c.map!=="r")return;nxB=N;const code=mk();ask("setup",null,{N,code}).then(s=>{if(s)NXT={N,code,s}}).catch(()=>{}).finally(()=>{nxB=0;if(+U.cfg.size!==N)prep()})}
async function begin(again){''')
r('const N=pos?pos.N:+c.size;if(c.opp==="net")return hostNet(pos||await ask','const N=pos?pos.N:+c.size;let rd=null;if(!pos&&!again&&c.map==="r"&&NXT?.N===N){rd=NXT.s;code=NXT.code;NXT=null}if(c.opp==="net")return hostNet(pos||rd||await ask')
r('s:pos||setup(N,"x",false)};','s:pos||(rd?cloneS(rd):setup(N,"x",false))};pos=pos||rd;')
r('fresh(pos?"":"Harita kuruluyor.");if(!pos){busy=true;draw();','fresh(pos?"":"Harita kuruluyor.");$("board").classList.toggle("hz",!pos);if(!pos){busy=true;draw();')
r('if(id!==run)return;G.s=cloneS(s)}launch()}','if(id!==run)return;G.s=cloneS(s)}launch();if($("board").classList.contains("hz")){$("board").classList.remove("hz");if(!calm)$("board").animate([{opacity:.0},{opacity:1}],{duration:240,easing:"ease-out"})}}')
r('function launch(){','function launch(){if(G.mode!=="ai"&&G.mode!=="two")$("board").classList.remove("hz");')
r('#tip{pointer-events:none}','#board.hz>*{opacity:0}#tip{pointer-events:none}')
r('[[6,"6×6, kısa"],[7,"7×7, geniş"]],c.size)','[[7,"7×7, normal"],[6,"6×6, hızlı"]],c.size)')
r('[["6","6×6, kısa"],["7","7×7, geniş"]],CC.size)','[["7","7×7, normal"],["6","6×6, hızlı"]],CC.size)')
r('CC={size:"6"','CC={size:"7"');r('lv:"a",size:6,','lv:"a",size:7,')
r('[["0","Fark etmez"],["6","6×6"],["7","7×7"]]','[["0","Fark etmez"],["7","7×7, normal"],["6","6×6, hızlı"]]')
r('{N:z||6,code:S0c=mk()}','{N:z||7,code:S0c=mk()}')
r('nzR=U=>{','nzR=U=>{if(!U.b7&&U.cfg){U.b7=1;U.cfg.size="7"}')
r('function form(){const c=U.cfg;','function form(){const c=U.cfg;setTimeout(prep,80);')
r('function over(w,why2){if(G.over)return;clean();','function over(w,why2){if(G.over)return;clean();setTimeout(prep,1500);')
open('page.html','w').write(h)
