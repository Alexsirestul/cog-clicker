// Offline support for the installed app. The game page is fetched fresh when online
// (so updates show up right away) and served from the cache when offline.
const V='cog-1797241233';
const CORE=['./','index.html','dev.html','manifest.webmanifest','icon-192.png','icon-512.png','icon-maskable-512.png','apple-touch-icon.png','favicon-64.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V&&k!=='cog-fonts').map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
  if(r.mode==='navigate'||u.pathname.endsWith('.html')){
    const k=u.pathname.endsWith('/dev.html')?'dev.html':'index.html';
    e.respondWith(fetch(r).then(res=>{if(res.ok){const c=res.clone();caches.open(V).then(x=>x.put(k,c))}return res}).catch(()=>caches.match(k)));return}
  if(u.origin===location.origin){e.respondWith(caches.match(r).then(m=>m||fetch(r)));return}
  // Google Fonts: use the cached copy, refresh it in the background
  if(/fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)){
    e.respondWith(caches.open('cog-fonts').then(c=>c.match(r).then(m=>{const f=fetch(r).then(res=>{c.put(r,res.clone());return res}).catch(()=>m);return m||f})))}
});
