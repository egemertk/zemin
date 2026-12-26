import {chromium} from 'playwright';import fs from 'fs';
const out=[],log=(...a)=>{console.log(...a);out.push(a.join(' '))},U='https://egemertk.github.io/zemin/',b=await chromium.launch(),er=[],[AD,SIFRE,YENI]=fs.readFileSync('hesap.txt','utf8').trim().split(' ');
const page=async(w=360)=>{const c=await b.newContext({viewport:{width:w,height:760}}),g=await c.newPage();g.on('pageerror',e=>er.push(e.message));await g.goto(U);await g.evaluate(()=>localStorage.setItem('zemin-1',JSON.stringify({les:4,spd:2})));await g.reload();await g.waitForTimeout(5000);return g};
const login=async(g,neu)=>{await g.click('#accb');await g.fill('#accu',AD);await g.fill('#accp',SIFRE);const t=Date.now();await g.click(neu?'#accnew':'#accgo');await g.waitForFunction(()=>!document.querySelector('#accgo').disabled,null,{timeout:30000});return(await g.locator('#accd').isVisible()?await g.locator('#acce').innerText():'GIRDI')+' '+(Date.now()-t)+'ms'};
const st=g=>g.evaluate(()=>{const u=JSON.parse(localStorage['zemin-1']);return u.r+' '+u.g+' '+JSON.parse(localStorage['zemin-past']||'[]').length});
try{const g=await page(1366);log('pc sayac',(await g.locator('#live').innerText()).replace(/\n/g,' '));
 if(YENI==='yeni'){log('ac',await login(g,true));await g.click('[data-c=ai]');await g.click('[data-k=side] [data-v=w]');await g.click('#go');await g.waitForTimeout(1500);
  const m=await g.evaluate(()=>{const B=document.querySelector('#board'),s={N:6,p:new Int8Array(36),s:new Int8Array(36),h:[0,0],t:0};for(const e of B.querySelectorAll('[data-i]')){const i=+e.dataset.i,l=e.ariaLabel;s.s[i]=/Kale/.test(l)?0:/Fil/.test(l)?1:2;const v=/taş/.test(l)?1:/şah/.test(l)?2:0;s.p[i]=/siyah/.test(l)?-v:v}return pickMove(new Brain,s,2)});
  for(const i of[m>>6,m&63]){const r=await g.locator(`#board [data-i="${i}"] rect.t`).boundingBox();await g.mouse.click(r.x+r.width/2,r.y+r.height/2)}
  await g.waitForTimeout(2500);await g.click('#quit');await g.click('#quit');await g.waitForTimeout(4000);log('pc',await st(g));await g.context().close()}
 const q=await page();log('telefon',await login(q),await st(q));await q.waitForTimeout(5000);log('son',await st(q))}catch(e){log('KIRILDI',e.message)}
log('hata',JSON.stringify(er));fs.appendFileSync('/tmp/sonuc.txt','\n--hesap--\n'+out.join('\n'));await b.close();process.exit(0);
