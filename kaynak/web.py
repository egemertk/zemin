# z3Fail
import hashlib,os,shutil,json,sys
T='test' in sys.argv;O='/home/claude/pwa/site-test' if T else '/home/claude/pwa/site';os.makedirs(O,exist_ok=True)
h=open('dist/index.html').read().replace('<!--WEBHEAD-->','<script>window.ZEMIN_APK=1</script><link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#1b1c1f"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-192.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black"><meta name="description" content="Taşın gücü kendinde değil, üzerinde durduğu karede. Satranç benzeri strateji oyunu."><meta property="og:title" content="Zemin"><meta property="og:description" content="Ezbersiz strateji oyunu. Gel oynayalım.">')
shutil.copy('/home/claude/pwa/node_modules/mqtt/dist/mqtt.min.js',O)
shutil.copy('dist/zemin3d.js',O);
z=hashlib.sha1(open('dist/zemin3d.js','rb').read()).hexdigest()[:8];h=h.replace('<script>window.ZEMIN_APK=1</script>',f'<script>window.ZEMIN_APK=1</script><script>window.Z3SRC="zemin3d.js?v={z}"</script>',1)
json.dump({"name":"Zemin Test" if T else "Zemin","short_name":"Zemin Test" if T else "Zemin","description":"Ezbersiz strateji oyunu","lang":"tr","id":"./","start_url":"./","scope":"./","display":"standalone","orientation":"portrait","background_color":"#1b1c1f","theme_color":"#1b1c1f","categories":["games"],"icons":[{"src":f"icon-{s}.png","sizes":f"{s}x{s}","type":"image/png","purpose":p} for s,p in((192,"any"),(512,"any"))]+[{"src":"icon-mask.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open(O+'/manifest.webmanifest','w'),ensure_ascii=False)
open(O+'/apk.json','w').write('{"v":'+open('/home/claude/repo/android/SURUM').read().strip()+'}')
if T:
    # test surumu: kayitlar, onbellek ve online kanal gercek siteden ayri; ilk aciliste gecmis kopyalanir
    assert h.count('"zemin-')>5; h=h.replace('"zemin-','"ztest-').replace("'zemin-","'ztest-").replace('<script>window.ZEMIN_APK=1</script>','<script>window.ZEMIN_APK=1</script><meta name="robots" content="noindex"><script>try{if(!localStorage["ztest-1"])for(const k of["1","past"]){const v=localStorage["zemin-"+k];if(v)localStorage["ztest-"+k]=v}}catch{}</script><style>body::before{content:"Test sürümü";display:block;text-align:center;font:650 13px/24px Archivo,system-ui,sans-serif;background:#a9803c;color:#14110a}body.play::before{display:none}</style>').replace('<title>Zemin','<title>Test, Zemin')
    for f in os.listdir('/home/claude/pwa/site'):
        if f.endswith(('.png','.webp','.bin','l3.js')):shutil.copy('/home/claude/pwa/site/'+f,O)
v=hashlib.sha1(h.encode()).hexdigest()[:10]
open(O+'/index.html','w').write(h.replace('<script>window.ZEMIN_APK=1</script>',f'<script>window.ZEMIN_APK=1;window.ZEMIN_V="{v}"</script>'))
open(O+'/sw.js','w').write('''const V="zemin-%s",F=["./","mqtt.min.js","manifest.webmanifest","icon-192.png","icon-512.png"];
/* sitede her yenileme en yeni sürümü açar; Android uygulamasında yeni sürüm Kur'a basılınca geçer */
const app=async()=>/ZeminApp/.test(navigator.userAgent)||!!await(await caches.open("zemin-mod")).match("app");
addEventListener("install",e=>e.waitUntil((async()=>{const c=await caches.open(V);await Promise.all(F.map(async f=>{const r=await fetch(f,{cache:"no-cache"});if(!r.ok)throw f;if(f==="./"&&!(await r.clone().text()).includes('ZEMIN_V="'+V.slice(6)+'"'))throw"eski kopya";await c.put(f,r)}));if(!await app())skipWaiting()})()));
addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith("zemin-")&&x!==V&&x!=="zemin-font"&&x!=="zemin-img"&&x!=="zemin-mod").map(x=>caches.delete(x)))).then(()=>clients.claim())));
addEventListener("message",e=>{if(e.data==="go")skipWaiting();if(e.data==="v")e.ports[0].postMessage(V.slice(6));if(e.data==="app")e.waitUntil(caches.open("zemin-mod").then(c=>c.put("app",new Response("1"))))});
async function page(){const old=await(await caches.open(V)).match("./");if(old&&await app())return old;const net=fetch("./",{cache:"no-cache"}).then(r=>{if(!r.ok)throw 0;return r});if(!old)return net;return Promise.race([net.catch(()=>old),new Promise(k=>setTimeout(k,3000,old))])}
addEventListener("fetch",e=>{const q=e.request,u=new URL(q.url);if(q.method!=="GET")return;if(/fonts\\.(googleapis|gstatic)\\.com$/.test(u.host))return e.respondWith(caches.open("zemin-font").then(async c=>await c.match(q)||fetch(q).then(r=>{c.put(q,r.clone());return r})));
if(u.origin!==location.origin||u.pathname.startsWith(new URL("test/",registration.scope).pathname)||/\\.(apk|json)$/.test(u.pathname))return;if(q.mode==="navigate")return e.respondWith(page());if(/\\.mp4$/.test(u.pathname)||q.headers.has("range"))return;if(/\\.(webp|bin)$|\\/l3\\.js$/.test(u.pathname))return e.respondWith(caches.open("zemin-img").then(async c=>{const o=await c.match(q);if(o)return o;const r=await fetch(q);if(r.ok){await c.put(q,r.clone());for(const k of await c.keys()){const x=new URL(k.url);if(x.pathname===u.pathname&&x.search!==u.search||/\\/d\\d-/.test(x.pathname)&&/\\/d\\d-/.test(u.pathname)&&x.pathname!==u.pathname)c.delete(k)}}return r}));e.respondWith(caches.open(V).then(async c=>await c.match(q,{ignoreSearch:true})||fetch(q)))});
'''%v);print('test' if T else 'surum',v)
if T:
    s=open(O+'/sw.js').read().replace('"zemin-','"ztest-');open(O+'/sw.js','w').write(s)
    import yasal;yasal.yaz(O)
