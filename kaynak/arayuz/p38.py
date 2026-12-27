# premove (on hamle) + telefonda hamle satiri basligin altinda + sagdaki listeye tiklama
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]);h=h.replace(a,b)
# --- hamle satiri
r('<div id="lgb"><div id="log"></div></div></div>','</div>')
r('<div id="wrap"><div class="row" id="top">','<div id="lgb"><div id="log"></div></div><div id="wrap"><div class="row" id="top">')
r('#hl3{position:absolute;','#game #lgb{grid-column:1/-1;height:34px;margin:0 -4px}#game #lgb #log{min-height:34px;gap:3px;padding:0 10px}#game #lgb #log button{min-height:32px;padding:3px 10px;font-size:15px}@media(min-width:900px){#game #lgb{display:none}}#hl3{position:absolute;')
r('$("lgb").onclick=$("nav").onclick=','$("lgb").onclick=$("mvl").onclick=$("nav").onclick=')
# --- on hamle
r('const human=()=>','''/* ön hamle: rakip düşünürken seçilir, sıra gelince yasalsa hemen oynanır */
const preOn=()=>!!G&&!inRv()&&duel()&&!G.over&&!G.wait&&vi<0&&G.s.t!==G.me,myT=()=>duel()&&!inRv()?G.me:pos().t;
function preL(){const s=cloneS(G.s),me=G.me?-1:1,L=[];for(let i=0;i<s.p.length;i++){if(s.p[i]*me<=0)continue;const q=cloneS(s);for(let j=0;j<q.p.length;j++)if(j!==i&&q.p[j]===me)q.p[j]=-me;for(const j of dests(q,i))L.push(i*64+j)}if(s.h[G.me]>0)s.p.forEach((v,i)=>{if(!v)L.push(DROP*64+i)});return L}
function preSet(m){G.pre=m;sel=peek=-1;tone(520,640,.05,.08,0,"sine");if((U.pmt||0)<3){U.pmt=(U.pmt||0)+1;tip("Ön hamle hazır. Vazgeçmek için tahtaya dokun")}draw()}
const human=()=>''')
r('L=human()?moves():[],tg=sel>=0?L.filter(m=>m>>6===sel).map(m=>m&63):[]','L=human()?moves():preOn()&&sel>=0?preL().filter(m=>G.s.p[m&63]*(G.me?-1:1)<=0):[],tg=sel>=0?L.filter(m=>m>>6===sel).map(m=>m&63):[]')
r('let fxR=0;function draw(a){','let fxR=0;function draw(a){if(G.pre!==undefined&&(human()||G.over))delete G.pre;')
r('grab:i=>human()&&s.p[i]*(s.t?-1:1)>0}','grab:i=>(human()||preOn())&&s.p[i]*(myT()?-1:1)>0}')
r(':G.arrow,badge:',':preOn()&&G.pre!==undefined?[[G.pre>>6,G.pre&63,"#7fdcff",G.me]]:G.arrow,badge:')
r('aria-pressed="${sel===DROP&&s.t===t}" ${s.h[t]&&human()&&s.t===t?"":"disabled"}','aria-pressed="${sel===DROP&&(preOn()?G.me:s.t)===t}" ${s.h[t]&&(human()&&s.t===t||preOn()&&t===G.me)?"":"disabled"}')
r('make(G.s,m);G.last=m;G.arrow=null;sel=peek=vi=-1;','make(G.s,m);G.last=m;G.arrow=null;{const k=sel,c=G.me?-1:1;sel=peek=vi=-1;if(duel()&&t!==G.me&&k>=0&&(k===DROP?G.s.h[G.me]>0:G.s.p[k]*c>0))sel=k}')
r('function turn(m,s0,o={}){','function turn(m,s0,o={}){const pm=duel()&&G.s.t===G.me?G.pre:undefined;if(pm!==undefined)o={...o,slow:false};')
r('busy=duel()&&G.s.t!==G.me;save();draw(a);if(busy&&G.mode==="ai")think()}','''busy=duel()&&G.s.t!==G.me;save();draw(a);if(busy&&G.mode==="ai")think();
 if(pm!==undefined){if(!L.includes(pm))return tip("Ön hamle artık oynanamıyor");const g=G,n=G.hist.length;busy=true;setTimeout(()=>{if(G!==g||g.over||g.hist.length!==n)return;busy=false;if(g.tc&&n>1)g.tick=Date.now();go(pm)},calm?60:330*[1.8,1,.5][U.spd])}}''')
r('if(G.quiz)return;if(!human()){','''if(G.quiz)return;if(preOn()){const had=sel>=0||G.pre!==undefined;if(sel>=0&&!mine&&preL().includes(sel*64+i))return preSet(sel*64+i);delete G.pre;peek=-1;if(mine){sel=sel===i?-1:i;return draw()}if(v&&!had)return spy(i);sel=-1;return draw()}
 if(!human()){''')
r('function grab(e,from,host){if(!human()||e.button)return;','function grab(e,from,host){if(!human()&&!preOn()||e.button)return;')
r('if(i>=0&&human()&&pos().p[i]*(pos().t?-1:1)>0)grab','if(i>=0&&(human()||preOn())&&pos().p[i]*(myT()?-1:1)>0)grab')
r('if(!human())return clean();dg.on=true;','if(!human()&&!preOn())return clean();dg.on=true;delete G.pre;')
r('v=(S.t?-1:1)*(dg.from<63','v=(myT()?-1:1)*(dg.from<63')
r('if(!human()||sel!==d.from)return draw();const m=d.from*64+i;','if(!human()&&!preOn()||sel!==d.from){sel=-1;return draw()}const m=d.from*64+i;if(preOn()){if(i>=0&&i!==d.from&&preL().includes(m))return preSet(m);sel=-1;return draw()}')
r('if(!b||!human())return;peek=-1;sel=','if(!b||!human()&&!preOn())return;delete G.pre;peek=-1;sel=')
open('page.html','w').write(h)
