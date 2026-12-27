/* ---- eşyükseltili çizim: ana ekrandaki canlı zemin ile bütün küçük resimler aynı bloklardan kurulur ---- */
const shade=(h,f)=>{const n=parseInt(h.slice(1),16),c=[n>>16,n>>8&255,n&255].map(v=>Math.round(f<1?v*f:v+(255-v)*(f-1)));return`rgb(${c})`},P2=[new Path2D(PLUS),new Path2D(PLUS),new Path2D(ELL)],PCR=new Path2D(CROWN);
/* a: karenin yarı genişliği; x,y: üst yüzün ortası; k: işaret (0-2) ya da renk */
function block(c,x,y,a,k,o={}){const b=a*.5,g=a*.955,gb=g*.5,H=(o.h??.62)*a,C=typeof k==="number"?COL[k]:k,al=o.al??1;c.globalAlpha=al;
 c.fillStyle=shade(C,.5);c.beginPath();c.moveTo(x-g,y);c.lineTo(x,y+gb);c.lineTo(x,y+gb+H);c.lineTo(x-g,y+H);c.fill();c.fillStyle=shade(C,.34);c.beginPath();c.moveTo(x+g,y);c.lineTo(x,y+gb);c.lineTo(x,y+gb+H);c.lineTo(x+g,y+H);c.fill();
 c.fillStyle=shade(C,(o.lit??1)*1.12);c.beginPath();c.moveTo(x-g,y);c.lineTo(x,y-gb);c.lineTo(x+g,y);c.lineTo(x,y+gb);c.closePath();c.fill();c.strokeStyle="rgba(255,255,255,.22)";c.lineWidth=Math.max(.7,a*.03);c.beginPath();c.moveTo(x-g,y);c.lineTo(x,y+gb);c.lineTo(x+g,y);c.stroke();
 if(typeof k==="number"&&!o.plain)sign(c,x,y,a,k,"#fff6e2",o.ga??.8);c.globalAlpha=1}
function sign(c,x,y,a,k,col,al=1,z=1){c.save();c.globalAlpha*=al;const u=a/60*z*1.02;/* işaret ekrana göre düz durur ki kale artı, fil çarpı görünsün */c.transform(u*1.28,0,0,u*.8,x,y);if(k===1)c.rotate(Math.PI/4);c.strokeStyle=col;c.lineWidth=4.2;c.lineCap=c.lineJoin="round";c.stroke(P2[k]);c.restore()}
function pawn(c,x,y,a,v,k,o={}){const w=v>0,K=Math.abs(v)===2,r=a*(K?.6:.53),ry=r*.5,h=a*(o.h??(K?.46:.34)),A=PCS[w?0:1];c.globalAlpha=o.al??1;
 c.fillStyle="rgba(0,0,0,.34)";c.beginPath();c.ellipse(x+a*.05,y+a*.05+(o.z||0),r*1.06,ry*1.06,0,0,7);c.fill();
 const g=c.createLinearGradient(x-r,0,x+r,0);g.addColorStop(0,A[1]);g.addColorStop(.35,A[0]);g.addColorStop(1,A[2]);c.fillStyle=g;c.beginPath();c.ellipse(x,y,r,ry,0,0,Math.PI);c.lineTo(x-r,y-h);c.ellipse(x,y-h,r,ry,0,Math.PI,0,true);c.closePath();c.fill();
 c.fillStyle=A[0];c.beginPath();c.ellipse(x,y-h,r,ry,0,0,7);c.fill();c.strokeStyle=A[3];c.lineWidth=Math.max(.8,a*.035);c.stroke();
 if(K){c.beginPath();c.ellipse(x,y-h,r*.82,ry*.82,0,0,7);c.stroke();c.save();const u=a/60*.72;c.transform(u*1.25,0,0,u*.85,x,y-h);c.fillStyle=A[3];c.fill(PCR);c.restore()}else if(k!==undefined&&k!==null)sign(c,x,y-h,a,k,A[3],1,.8);c.globalAlpha=1}
const cvs=(e,w,h)=>{const d=Math.min(2,devicePixelRatio||1);if(e.width!==Math.round(w*d)||e.height!==Math.round(h*d)){e.width=Math.round(w*d);e.height=Math.round(h*d)}const c=e.getContext("2d");c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,w,h);return c};
const star=(c,x,y,r,col)=>{c.fillStyle=col;c.beginPath();for(let i=0;i<16;i++){const q=i*Math.PI/8,R=i%2?r*.42:i%4?r*.72:r;c.lineTo(x+Math.cos(q)*R,y+Math.sin(q)*R)}c.fill()};
/* küçük resimler; adı data-art ile verilir */
const ART={
 net(c,w,h){const a=w*.225,y=h*.55;block(c,w*.27,y,a,0);block(c,w*.73,y,a,2);pawn(c,w*.27,y,a,1,0,{h:.42});pawn(c,w*.73,y,a,-1,2,{h:.42});star(c,w*.5,h*.22,w*.125,"#ffd76a");star(c,w*.5,h*.22,w*.06,"#fff")},
 ai(c,w,h){const a=w*.265;block(c,w*.5,h*.66,a*1.1,1,{plain:1,h:.5});const x=w*.5,y=h*.66,r=a*.62,H=a*.95;c.strokeStyle="#f4eddd";c.lineWidth=a*.07;c.beginPath();c.moveTo(x,y-H);c.lineTo(x,y-H-a*.42);c.stroke();pawn(c,x,y,a*1.17,-1,null,{h:.81});c.fillStyle="#ffd76a";c.beginPath();c.arc(x,y-H-a*.46,a*.13,0,7);c.fill();c.fillStyle="#7fe0ff";for(const s of[-1,1]){c.beginPath();c.roundRect(x+s*a*.24-a*.09,y-H*.46,a*.18,a*.25,a*.07);c.fill()}},
 two(c,w,h){const a=w*.25;block(c,w*.5-a*.5,h*.5,a,2);block(c,w*.5+a*.5,h*.5+a*.5,a,0);pawn(c,w*.5-a*.5,h*.49,a,-1,2);pawn(c,w*.5+a*.5,h*.49+a*.5,a,1,0)},
 ed(c,w,h){const a=w*.225,x=w*.5,y=h*.52;block(c,x,y-a*.5,a,1);block(c,x-a,y,a,0);block(c,x,y+a*.5,a,2);block(c,x+a,y-a*.55,a,1,{lit:1.15})},
 pz(c,w,h){const a=w*.25;block(c,w*.5-a*.5,h*.56,a,0);block(c,w*.5+a*.5,h*.56+a*.5,a,1);pawn(c,w*.5-a*.5,h*.55,a,-2);pawn(c,w*.5+a*.5,h*.55+a*.5,a,1,1);star(c,w*.5-a*.5,h*.16,a*.34,"#ffd76a")},
 coin(c,w,h){coinAt(c,w/2,h/2,w*.44)},
 chest(c,w,h){const a=w*.4;block(c,w/2,h*.44,a,"#b9812b",{h:.66});block(c,w/2,h*.36,a*1.04,"#d9a53c",{h:.14});c.fillStyle="#3a2508";c.beginPath();c.arc(w/2,h*.44+a*.62,a*.12,0,7);c.fill()}};
LIG.forEach((L,l)=>ART["lig"+l]=(c,w,h)=>{const a=w*.33,C=L[1],n=1+(l>1)+(l>3);for(let i=0;i<n;i++)block(c,w/2,h*.66-i*a*.36,a*(1-i*.13),i%2?shade2(C,1.16):C,{h:.4});pawn(c,w/2,h*.655-(n-1)*a*.36,a*.86,l<2?1:l<4?-1:2,l%3)});
function shade2(h,f){const n=parseInt(h.slice(1),16);return"#"+[n>>16,n>>8&255,n&255].map(v=>Math.min(255,Math.round(v*f)).toString(16).padStart(2,"0")).join("")}
function coinAt(c,x,y,r){c.fillStyle="#8f5d10";c.beginPath();c.arc(x,y+r*.13,r,0,7);c.fill();c.fillStyle="#f0b93a";c.beginPath();c.arc(x,y-r*.03,r*.97,0,7);c.fill();c.strokeStyle="#ffe08a";c.lineWidth=r*.11;c.beginPath();c.arc(x,y-r*.03,r*.76,0,7);c.stroke();c.save();c.translate(x,y-r*.03);c.scale(r/30,r/30);c.fillStyle="#7a4d08";c.fill(PCR);c.restore()}
const arts=el=>{for(const e of el.querySelectorAll("canvas[data-art]")){const w=e.clientWidth,h=e.clientHeight;if(w&&!window.Z3?.art(e)){if(!ART[e.dataset.art])continue;const c=cvs(e,w,h),W=Math.min(w,h*1.4);c.translate((w-W)/2,0);ART[e.dataset.art](c,W,h)}}},artc=(n,x="")=>`<canvas data-art="${n}" class="art ${x}" aria-hidden="true"></canvas>`;
const nodeArt=(e,k,o)=>{e.style.opacity=o.al??1;if(window.Z3?.node(e,k,o))return;const w=e.clientWidth,h=e.clientHeight,c=cvs(e,w,h),a=w*.47,y=h-a*1.02;if(o.gate){block(c,w/2,y,a,o.c,{h:.75,al:o.al});pawn(c,w/2,y-1,a,-2,0,{al:o.al})}else{block(c,w/2,y,a,k,{al:o.al,ga:o.now?0:.85});if(o.now)pawn(c,w/2,y-1,a,1,k)}};
/* ---- ana ekrandaki canlı zemin: taş zıplar, bıraktığı kare batıp yeni işaretiyle çıkar ---- */
const HERO={raf:0,t0:0,an:null,bits:[],drop:[],shake:0,next:0,s:null,B:null};
function heroStart(){if(window.Z3?.start())return;const H=HERO;cancelAnimationFrame(H.raf);if(!H.s||!legal(H.s).length||H.k>60){H.s=setup(6,mk(),false);H.k=0;H.t0=performance.now()}H.B??=new Brain;H.an=null;H.next=performance.now()+(calm?1e12:2100);heroDraw(performance.now())}
function heroStop(){window.Z3?.stop();cancelAnimationFrame(HERO.raf);HERO.raf=0}
let hLast=0;function heroDraw(now){const H=HERO,e=$("demo");if($("home").hidden)return;H.raf=calm?0:requestAnimationFrame(heroDraw);if(document.hidden||scrollY>e.clientHeight+80||(!H.an&&!H.bits.length&&!H.drop.length&&now-hLast<40&&now-H.t0>1700))return;hLast=now;
 const w=e.clientWidth,h=e.clientHeight;if(!w)return;const c=cvs(e,w,h),wide=w>700,a=wide?Math.min(56,w*.052):Math.min(44,w*.093),cx=wide?w*.71:w*.5,cy=h*(wide?.53:.645)-a*2.5+(wide?0:a*.35),N=6,s=H.s;
 if(!H.an&&now>H.next&&!calm){const m=pickMove(H.B,s,2);if(m<0){H.k=99;return heroStart()}const s0=cloneS(s);make(s,m);H.k++;H.an={m,s0,t:now,hit:false};H.next=now+2000}
 const A=H.an,T=A?Math.min(1,(now-A.t)/620):1,from=A?A.m>>6:-1,to=A?A.m&63:-1;if(A&&T>.92&&!A.hit){A.hit=true;const cap=from!==DROP&&A.s0.p[to];if(cap){H.shake=now;const[x,y]=xy(to);for(let i=0;i<16;i++){const q=Math.random()*6.3,v=1+Math.random()*2.4;H.bits.push({x,y:y-a*.4,vx:Math.cos(q)*v*a/20,vy:-Math.random()*3.4*a/20-1.4,r:a*(.07+Math.random()*.1),c:cap>0?"#f1e7d2":i%3?"#33363d":"#ffd76a",t:now})}}if(from!==DROP)H.drop.push({i:from,k0:A.s0.s[from],t:now-60});H.drop.push({i:to,q:1,t:now})}
 if(A&&now-A.t>1000)H.an=null;H.drop=H.drop.filter(d=>now-d.t<520);
 function xy(i){const C=i%N,R=i/N|0;return[cx+(C-R)*a,cy+(C+R)*a*.5]}
 const sh=now-H.shake<220?Math.sin(now/14)*a*.07*(1-(now-H.shake)/220):0;c.save();c.translate(sh,sh*.6);
 const wave=i=>0,age=now-H.t0,intro=i=>{if(calm)return 0;const d=age-(i%N+(i/N|0))*70;if(d<0)return 1;const u=Math.min(1,d/520);return(1-u)**3};
 const order=[...Array(36).keys()].sort((p,q)=>(p%N+(p/N|0))-(q%N+(q/N|0)));
 for(const i of order){const[x,y0]=xy(i),u=intro(i);if(u>=1)continue;let z=wave(i)+u*a*3.2,k=s.s[i];const d=H.drop.find(d=>d.i===i);if(d){const v=(now-d.t)/520;if(!d.q&&v<.5)k=d.k0}else if(A&&!A.hit&&i===from)k=A.s0.s[i];
  block(c,x,y0+z,a,k,{al:1-u});let p=s.p[i];if(A&&T<1&&i===to&&!A.hit)p=A.s0.p[to];if(p&&!(A&&T<1&&A.hit&&i===to&&T<1)){const pu=calm?0:Math.max(0,1-Math.max(0,age-650-(i%N+(i/N|0))*60)/380);if(pu<1)pawn(c,x,y0+z-pu*pu*a*4,a,p,k,{al:1-pu*.5})}
  if(A&&T<1&&A.hit&&i===to)pawn(c,x,y0+z,a,s.p[to],s.s[to])}
 if(A&&T<1&&!A.hit){const[x1,y1]=xy(to),[x0,y0]=from===DROP?[x1,y1-a*5]:xy(from),q=T<.5?2*T*T:1-(2-2*T)**2/2,z=from===DROP?0:Math.sin(q*Math.PI)*a*1.25;pawn(c,x0+(x1-x0)*q,y0+(y1-y0)*q-z,a,s.p[to],from===DROP?undefined:q<.6?A.s0.s[from]:s.s[to],{z})}
 for(const b of H.bits){b.x+=b.vx;b.y+=b.vy;b.vy+=.2;const o=1-(now-b.t)/800;c.globalAlpha=Math.max(0,o);c.fillStyle=b.c;c.beginPath();c.moveTo(b.x-b.r*1.4,b.y);c.lineTo(b.x,b.y-b.r);c.lineTo(b.x+b.r*1.4,b.y);c.lineTo(b.x,b.y+b.r);c.fill()}c.globalAlpha=1;H.bits=H.bits.filter(b=>now-b.t<800);c.restore()}
/* ---- 3×3 küçük sahneler: her ders kartı konusunu kendi oynatır ---- */
const MINI={
 "b-0":["021100220",{0:1},["0-2","2-6","6-1"]],"b-1":["201002120",{4:1},["4-1","1-4","4-0"],4],"b-2":["021102010",{0:1,2:-1,6:-1},["0-2","2-6"]],"b-3":["012102120",{8:-1},[".-4","4-1"]],
 "a-0":["021102010",{0:1,6:1},["0-2","6-0","0-8"],0],"a-1":["210201021",{4:1,8:1,0:-2},["4-1","8-4"],4],"a-2":["120201021",{0:1},["0-8","8-0"],0],"a-3":["210201102",{4:-1,7:1,0:-2},["4-5","7-4"],4],"a-4":["201120102",{4:-2,7:1},["4-5","7-4"],4],"a-5":["120120201",{1:-2},[".-7"],7],"a-6":["210201021",{4:1,2:-1,8:1},["4-5","2-0","8-4"],4]};
let mnT=0;function minis(el){clearInterval(mnT);const L=[...el.querySelectorAll("svg[data-mini]")].map(e=>{const[S,P,M,st]=MINI[e.dataset.mini],o={e,M,st,n:-1,S,P};o.reset=()=>{o.s={N:3,p:new Int8Array(9),s:Int8Array.from(S,Number),h:[3,3],t:0};for(const i in P)o.s.p[i]=P[i];o.n=0;paint(e,o.s,{star:st})};o.reset();return o});if(calm||!L.length)return;let k=0;mnT=setInterval(()=>{if(el.hidden){clearInterval(mnT);return}if(document.hidden)return;k++;L.forEach((o,j)=>{if((k+j)%3)return;const r=o.e.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;if(o.n>=o.M.length){o.e.animate([{opacity:1},{opacity:.15},{opacity:1}],{duration:420});setTimeout(o.reset,200);return}const[f,t]=o.M[o.n++].split("-"),m=(f==="."?DROP:+f)*64+ +t,s0=cloneS(o.s);o.s.t=f==="."?0:o.s.p[f]>0?0:1;s0.t=o.s.t;make(o.s,m);paint(o.e,o.s,{star:o.st});act(o.e,s0,m)})},480)}
/* üç boyutlu çizici hazır olunca açık ekran yeniden çizilir */
window.z3Ready=()=>{const t=TABS.find(t=>!$(t).hidden);if(!t)return;if(t==="home"){cancelAnimationFrame(HERO.raf);heroStart()}arts($(t));dayArt($(t));if($("lgd").open)road()};
window.ZG={get SETS(){return SETS},get COL(){return COL},get hsl(){return hsl},get PCS(){return PCS},get LIG(){return LIG},get P2(){return P2},get setup(){return setup},get mk(){return mk},get pickMove(){return pickMove},get make(){return make},get DROP(){return DROP},get Brain(){return Brain},get calm(){return calm},get un(){return un},get dZ(){return dZ},get day(){return day},get el(){return $}};
