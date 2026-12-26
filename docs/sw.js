const V="zemin-6703dffd04",F=["./","mqtt.min.js","manifest.webmanifest","icon-192.png","icon-512.png"];
addEventListener("install",e=>e.waitUntil(caches.open(V).then(c=>Promise.all(F.map(f=>fetch(f,{cache:"no-cache"}).then(r=>{if(!r.ok)throw f;return c.put(f,r)}))))));
addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith("zemin-")&&x!==V&&x!=="zemin-font").map(x=>caches.delete(x)))).then(()=>clients.claim())));
addEventListener("message",e=>{if(e.data==="go")skipWaiting()});
addEventListener("fetch",e=>{const q=e.request,u=new URL(q.url);if(q.method!=="GET")return;if(/fonts\.(googleapis|gstatic)\.com$/.test(u.host))return e.respondWith(caches.open("zemin-font").then(async c=>await c.match(q)||fetch(q).then(r=>{c.put(q,r.clone());return r})));
if(u.origin!==location.origin||/\.(apk|json)$/.test(u.pathname))return;e.respondWith(caches.open(V).then(async c=>await c.match(q.mode==="navigate"?"./":q,{ignoreSearch:true})||fetch(q)))});
