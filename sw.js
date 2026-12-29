const CACHE = "precocerto-burger-v10";
const ASSETS = ["./", "index.html", "venda.html", "manifest.webmanifest", "icons/icon-192.png?v=2", "icons/icon-512.png?v=2", "icons/icon-maskable-512.png?v=2"];
self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => Promise.allSettled(ASSETS.map(a => c.add(a)))).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  const url = new URL(e.request.url);
  if (e.request.headers.get("range") || url.pathname.endsWith(".mp4")) return;
  const isAppPage = e.request.mode === "navigate" && (url.pathname.endsWith("/") || url.pathname.endsWith("/index.html") || url.pathname.endsWith("/venda.html"));
  if (isAppPage) {
    e.respondWith(fetch(e.request).then(r => {
      const copy = r.clone();
      const page = url.pathname.endsWith("/venda.html") ? "venda.html" : "index.html";
      caches.open(CACHE).then(c => c.put(page, copy));
      return r;
    }).catch(() => caches.match(url.pathname.endsWith("/venda.html") ? "venda.html" : "index.html")));
    return;
  }
  e.respondWith(caches.match(e.request).then(hit => hit || fetch(e.request).then(r => {
    const copy = r.clone();
    caches.open(CACHE).then(c => c.put(e.request, copy));
    return r;
  })));
});
