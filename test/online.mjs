import {chromium} from 'playwright';import mqtt from 'mqtt';import fs from 'fs';
const out=[],log=(...a)=>{console.log(...a);out.push(a.join(' '))};
for(const u of['wss://broker.emqx.io:8084/mqtt','wss://broker.hivemq.com:8884/mqtt','wss://mqtt.eclipseprojects.io/mqtt'])await new Promise(ok=>{const t=Date.now(),c=mqtt.connect(u,{connectTimeout:9000,reconnectPeriod:0});let d=0;const f=x=>{if(d++)return;log(u,x,Date.now()-t+'ms');c.end(true);ok()};c.on('connect',()=>f('BAGLANDI'));c.on('error',e=>f('HATA '+e.message));c.on('close',()=>f('KAPANDI'));setTimeout(()=>f('ZAMAN ASIMI'),10000)});
const U='https://egemertk.github.io/zemin/',b=await chromium.launch(),er=[];
const page=async u=>{const c=await b.newContext({viewport:{width:360,height:700}}),g=await c.newPage();g.on('pageerror',e=>er.push(e.message));await g.goto(u);return g};
const n=g=>g.locator('#log button').count(),vis=(g,s)=>g.locator(s).isVisible();
async function mv(g){const m=await g.evaluate(()=>{const B=document.querySelector('#board'),s={N:6,p:new Int8Array(36),s:new Int8Array(36),h:[0,0],t:0};for(const e of B.querySelectorAll('[data-i]')){const i=+e.dataset.i,l=e.ariaLabel;s.s[i]=/Kale/.test(l)?0:/Fil/.test(l)?1:2;const v=/taş/.test(l)?1:/şah/.test(l)?2:0;s.p[i]=/siyah/.test(l)?-v:v}for(const b of document.querySelectorAll('.hand'))s.h[+b.dataset.h]=+b.textContent.replace(/\D/g,'');s.t=+document.querySelector('#bot .hand').dataset.h;return pickMove(new Brain,s,2)});
 const ck=async i=>{const r=await g.locator(`#board [data-i="${i}"] rect.t`).boundingBox();await g.mouse.click(r.x+r.width/2,r.y+r.height/2)};if(m>>6===63)await g.locator('#bot .hand').click();else await ck(m>>6);await ck(m&63)}
try{const g=await page(U);await g.waitForTimeout(12000);log('sayac',await vis(g,'#live')?(await g.locator('#live').innerText()).replace(/\n/g,' '):'YOK');
 await g.click('[data-c=net]');await g.click('#go');await g.waitForTimeout(3000);const code=await g.locator('#lcode').innerText();log('masa',code);const q=await page(U+'#masa-'+code);
 for(let i=0;i<20&&!await vis(q,'#game');i++)await q.waitForTimeout(1000);log('mac acildi',await vis(g,'#game'),await vis(q,'#game'));
 let T=[];for(let k=0;k<10;k++){if(await vis(g,'#end')||await vis(q,'#end'))break;const w=await g.locator('#bot .on').count()?g:q,o=w===g?q:g,c=await n(o),t=Date.now();await mv(w);while(await n(o)===c&&Date.now()-t<9000)await o.waitForTimeout(20);T.push(Date.now()-t);await o.waitForTimeout(700)}
 log('hamle',await n(g),await n(q),'iletim ms',T.join(','));
 const a=await page(U),d=await page(U);for(const x of[a,d]){await x.waitForTimeout(3000);await x.click('[data-c=net]');await x.click('#quick')}const t=Date.now();while(!(await vis(a,'#game')&&await vis(d,'#game'))&&Date.now()-t<25000)await a.waitForTimeout(200);log('rastgele',await a.locator('#ttl').innerText(),await d.locator('#ttl').innerText(),Date.now()-t+'ms')}catch(e){log('KIRILDI',e.message)}
log('sayfa hatasi',JSON.stringify(er));const r=await fetch(U+'Zemin.apk');log('apk',r.status,(await r.arrayBuffer()).byteLength,r.headers.get('content-type'));
fs.writeFileSync('/tmp/sonuc.txt',out.join('\n'));await b.close();process.exit(0);
