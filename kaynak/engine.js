/* Zemin motoru. İşaretler: 0 kale, 1 fil, 2 at. Taşlar: ±1 taş, ±2 şah (artı: alttaki oyuncu, sıra 0). Hamle: kaynak*64+hedef, kaynak 63 ise elden koyma. */
const DROP=63,TB={};
function tab(N){if(TB[N])return TB[N];const C=N*N,ray=[],kn=[],kg=[],D=[[-1,0],[1,0],[0,-1],[0,1],[-1,-1],[-1,1],[1,-1],[1,1]],ok=(r,c)=>r>=0&&c>=0&&r<N&&c<N;
 for(let i=0;i<C;i++){const r=i/N|0,c=i%N;ray.push(D.map(([a,b])=>{const l=[];for(let x=r+a,y=c+b;ok(x,y);x+=a,y+=b)l.push(x*N+y);return l}));kg.push(D.map(([a,b])=>ok(r+a,c+b)?(r+a)*N+c+b:-1).filter(x=>x>=0));const k=[];for(let a=-2;a<3;a++)for(let b=-2;b<3;b++)if(Math.abs(a*b)===2&&ok(r+a,c+b))k.push((r+a)*N+c+b);kn.push(k)}
 let z=88172645;const rnd=()=>{z^=z<<13;z^=z>>>17;z^=z<<5;return z|0};
 return TB[N]={N,C,ray,kn,kg,zp:Array.from({length:C},()=>Array.from({length:5},rnd)),zs:Array.from({length:C},()=>[rnd(),rnd(),rnd()]),zh:Array.from({length:2},()=>Array.from({length:24},rnd)),zt:rnd()}}
const cloneS=s=>({N:s.N,p:Int8Array.from(s.p),s:Int8Array.from(s.s),h:[s.h[0],s.h[1]],t:s.t});
function dests(s,i,out=[]){const T=tab(s.N),v=s.p[i],me=v>0?1:-1,p=s.p;if(v===2||v===-2){for(const j of T.kg[i])if(p[j]*me<=0)out.push(j);return out}
 const g=s.s[i];if(g===2){for(const j of T.kn[i])if(p[j]*me<=0)out.push(j);return out}
 const R=T.ray[i],a=g?4:0;for(let d=a;d<a+4;d++){const l=R[d];for(let q=0;q<l.length;q++){const j=l[q],x=p[j];if(x*me<=0)out.push(j);if(x)break}}return out}
function kingAt(s,t){return s.p.indexOf(t?-2:2)}
function hit(s,i,by){/* by tarafı i karesini vuruyor mu */const T=tab(s.N),p=s.p,o=by?-1:1,R=T.ray[i];for(let d=0;d<8;d++){const l=R[d];for(let q=0;q<l.length;q++){const x=p[l[q]];if(x){if(x*o>0&&(x*o===2?q===0:s.s[l[q]]===(d<4?0:1)))return true;break}}}
 const K=T.kn[i];for(let q=0;q<K.length;q++)if(p[K[q]]===o&&s.s[K[q]]===2)return true;return false}
const check=(s,t=s.t)=>hit(s,kingAt(s,t),1-t);
function make(s,m){const a=m>>6,b=m&63,t=s.t;s.t=1-t;if(a===DROP){s.p[b]=t?-1:1;s.h[t]--;return 0}const c=s.p[b];if(c)s.h[t]++;s.p[b]=s.p[a];s.p[a]=0;s.s[a]=s.s[a]===2?0:s.s[a]+1;return c}
function undo(s,m,c){const a=m>>6,b=m&63,t=1-s.t;s.t=t;if(a===DROP){s.p[b]=0;s.h[t]++;return}s.p[a]=s.p[b];s.p[b]=c;if(c)s.h[t]--;s.s[a]=s.s[a]?s.s[a]-1:2}
const _d=[];
function pseudo(s,cap){const m=[],me=s.t?-1:1,p=s.p,C=p.length;for(let i=0;i<C;i++)if(p[i]*me>0){_d.length=0;dests(s,i,_d);for(const j of _d)if(!cap||p[j])m.push(i*64+j)}if(!cap&&s.h[s.t]>0)for(let i=0;i<C;i++)if(!p[i])m.push(DROP*64+i);return m}
function legal(s){return pseudo(s).filter(m=>{const c=make(s,m),bad=check(s,1-s.t);undo(s,m,c);return!bad})}
function evalS(s){const T=tab(s.N),p=s.p,C=p.length;let e=0;const k0=kingAt(s,0),k1=kingAt(s,1);for(let i=0;i<C;i++){const v=p[i];if(v!==1&&v!==-1)continue;const k=v>0?k1:k0;_d.length=0;dests(s,i,_d);let w=100+3*_d.length;for(const j of _d){if(p[j])w+=6;const dr=(j/T.N|0)-(k/T.N|0),dc=j%T.N-k%T.N;if(dr<2&&dr>-2&&dc<2&&dc>-2)w+=7}e+=v*w}
 let a=0;for(const j of T.kg[k0])if(p[j]>0)a++;e+=8*Math.min(a,4);a=0;for(const j of T.kg[k1])if(p[j]<0)a++;e-=8*Math.min(a,4);e+=112*(s.h[0]-s.h[1]);return s.t?-e:e}
const MATE=20000;
class Brain{constructor(){this.tt=new Map}
 hash(s){const T=tab(s.N);let h=s.t?T.zt:0;for(let i=0;i<s.p.length;i++){h^=T.zs[i][s.s[i]];if(s.p[i])h^=T.zp[i][s.p[i]+2]}return h^T.zh[0][s.h[0]]^T.zh[1][s.h[1]]}
 q(s,a,b,d){this.n++;const e=evalS(s);if(e>=b||!d)return e;if(e>a)a=e;for(const m of pseudo(s,true)){const c=make(s,m);if(hit(s,kingAt(s,1-s.t),s.t)){undo(s,m,c);continue}const v=-this.q(s,-b,-a,d-1);undo(s,m,c);if(v>=b)return v;if(v>a)a=v}return a}
 ab(s,d,a,b,ply){if((++this.n&511)===0&&performance.now()>this.stop)throw 0;const chk=check(s);if(chk&&ply<14)d++;if(d<=0)return this.q(s,a,b,4);const key=this.hash(s),t=this.tt.get(key);let hm=-1;if(t){hm=t.m;if(t.d>=d&&Math.abs(t.v)<MATE-100){if(t.f===0||t.f===1&&t.v>=b||t.f===2&&t.v<=a)return t.v}}
  const M=pseudo(s),K=this.kl[ply]||0,w=new Map;for(const m of M)w.set(m,m===hm?9:s.p[m&63]?5:m===K?4:(m>>6)===DROP?1:2);M.sort((x,y)=>w.get(y)-w.get(x)||(this.hs[y]||0)-(this.hs[x]||0));
  let best=-1e9,bm=-1,A=a;for(const m of M){const c=make(s,m);if(hit(s,kingAt(s,1-s.t),s.t)){undo(s,m,c);continue}let v;try{v=-this.ab(s,d-1,-b,-a,ply+1)}finally{undo(s,m,c)}if(v>best){best=v;bm=m}if(v>a)a=v;if(a>=b){if(!c){this.kl[ply]=m;this.hs[m]=(this.hs[m]||0)+d*d}break}}
  if(bm<0)return-MATE+ply;if(this.tt.size>250000)this.tt.clear();this.tt.set(key,{d,v:best,m:bm,f:best>=b?1:best<=A?2:0});return best}
 /* kök arama: hamleleri puanlarıyla döndürür. wide: bu kadar puan yakınındaki hamlelerin puanı kesin hesaplanır */
 go(s0,depth,ms=1e9,wide=0,ban){const s=cloneS(s0);this.n=0;this.kl=[];this.hs={};this.stop=performance.now()+ms;let R=legal(s).map(m=>({m,v:0}));if(!R.length)return R;this.depth=0;
  for(let d=1;d<=depth;d++){let a=-1e9;const N=[];try{for(const r of R){const c=make(s,r.m);let v;try{v=ban&&ban.has(sig(s))?-30:-this.ab(s,d-1,-1e9,a>-1e8?-(a-wide-1):1e9,1)}finally{undo(s,r.m,c)}N.push({m:r.m,v});if(v>a)a=v}}catch(e){if(e!==0)throw e;if(N.length>1&&N[0].m===R[0].m){N.sort((x,y)=>y.v-x.v);if(N[0].v>N.find(x=>x.m===R[0].m).v)R=[N[0],...R.filter(x=>x.m!==N[0].m)]}break}
   R=N.sort((x,y)=>y.v-x.v);this.depth=d;if(R[0].v>MATE-100||R.length===1)break}return R}}
const sig=s=>s.p.join()+s.s.join("")+s.h+s.t;
function rng(code){let h=2166136261;for(const c of code)h=Math.imul(h^c.charCodeAt(0),16777619);return()=>{h=h+0x6D2B79F5|0;let t=Math.imul(h^h>>>15,1|h);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const LAY={6:[[31,32,33,34,25,26,27,28],31,4],7:[[42,43,44,45,46,47,48,36,38,40],43,5]};
/* aynı kod her cihazda aynı haritayı verir. Haritalar denge aramasından geçer */
/* beyaz 2. hamlesinde mat edebiliyor mu: bütün ilk hamleler ve yanıtlar denenir */
function quickMate(s){for(const w of legal(s)){const c=make(s,w);for(const r of legal(s)){const d=make(s,r);let f=false;for(const m of legal(s)){const e=make(s,m);f=check(s)&&!legal(s).length;undo(s,m,e);if(f)break}undo(s,r,d);if(f){undo(s,w,c);return true}}undo(s,w,c)}return false}
function setup(N,code,bal=true){const R=rng(N+code),C=N*N,[pos,k0,kn]=LAY[N],B=new Brain;for(let tr=0;;tr++){const s={N,p:new Int8Array(C),s:new Int8Array(C),h:[0,0],t:0};for(let i=0;i<=(C-1)/2;i++)s.s[i]=s.s[C-1-i]=R()*3|0;const k=k0+(R()*kn|0);for(const q of pos){s.p[q]=q===k?2:1;s.p[C-1-q]=q===k?-2:-1}
 const n=[0,0,0];for(const x of s.s)n[x]++;if(Math.min(...n)<C*.22)continue;
 let bad=false;for(let i=0;i<C&&!bad;i++)if(s.p[i])bad=dests(s,i).some(j=>s.p[j]);if(bad)continue;if(!bal)return s;B.tt.clear();const v=B.go(s,3)[0].v;if(v<=BAL[1]&&v>=BAL[0]&&!quickMate(s)&&B.go(s,4)[0].v<25||tr>2e4)return s}}
const BAL=[-60,60];
/* seviyeler: derinlik, süre, hata payı (puan), dalgınlık olasılığı */
const LV=[{d:1,e:150,b:.66,m:.05},{d:1,e:100,b:.35,m:.3},{d:1,e:48,b:.1,m:.9},{d:2,e:45,b:.06},{d:3,e:42,b:.02},{d:4,e:10,b:0,ms:2000},{d:12,e:0,b:0,ms:3500}];
function pickMove(B,s,l,ban,cap){const L=LV[l],R=B.go(s,L.d,Math.min(cap||1e9,L.ms||4000),L.e*3,ban);if(!R.length)return-1;let M=R.filter(r=>r.v>MATE-3);if(M.length){if(Math.random()<(L.m??1)||M.length===R.length)return R[0].m;for(const r of M)R.splice(R.indexOf(r),1)}if(L.b&&Math.random()<L.b)return R[Math.random()*R.length|0].m;if(!L.e)return R[0].m;let b=null,bv=-1e9;for(const r of R){if(r.v<R[0].v-L.e*3)continue;const v=r.v+(Math.random()+Math.random()-1)*L.e;if(v>bv){bv=v;b=r}}return b.m}
/* n hamlede mat: tam arama */
function mateIn(s,n,all){const out=[];for(const m of legal(s)){const c=make(s,m);let ok=true;const chk=check(s);if(n===1&&!chk){const L=legal(s);ok=!L.length}else{const L=legal(s);if(L.length){if(n===1)ok=false;else for(const r of L){const d=make(s,r);let g=false;for(let k=1;k<n&&!g;k++)g=mateIn(s,k).length>0;undo(s,r,d);if(!g){ok=false;break}}}}undo(s,m,c);if(ok){out.push(m);if(!all)return out}}return out}
/* konum kodu: Z + boy + kare başına bir harf (taş×3 + işaret) + eller + sıra */
const encP=s=>"Z"+s.N+[...s.p].map((v,i)=>"abcdefghijklmno"[(v+2)*3+s.s[i]]).join("")+s.h[0]+s.h[1]+s.t;
function decP(c){const m=/^Z([67])([a-o]+)(\d)(\d)([01])$/.exec(String(c).trim());if(!m||m[2].length!==m[1]*m[1])return null;const q=[...m[2]].map(x=>x.charCodeAt(0)-97);return{N:+m[1],p:Int8Array.from(q,x=>(x/3|0)-2),s:Int8Array.from(q,x=>x%3),h:[+m[3],+m[4]],t:+m[5]}}
/* oynanabilir mi? değilse nedeni */
function why(s){const n=v=>s.p.filter(x=>x===v).length;if(n(2)!==1)return"Beyazın tam bir şahı olmalı.";if(n(-2)!==1)return"Siyahın tam bir şahı olmalı.";if(n(1)+n(-1)+s.h[0]+s.h[1]>20)return"En fazla 20 taş olabilir.";if(!(n(1)+n(-1)+s.h[0]+s.h[1]))return"En az bir taş ekle.";if(check(s,1-s.t))return(s.t?"Beyaz":"Siyah")+" şah şu an alınabilir durumda. Şahı taşı ya da sırayı değiştir.";if(!legal(s).length)return"Sıradaki oyuncunun hamlesi yok.";return""}
