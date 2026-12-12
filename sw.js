const CACHE = "pac-v6";
const SHELL = ["./", "./index.html", "./manifest.webmanifest", "./icon.svg", "./etfs.json"];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)));
  self.skipWaiting();
});

// Cancella le cache delle versioni precedenti, altrimenti restano in uso.
self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (e) => {
  const url = new URL(e.request.url);
  // I prezzi sempre dalla rete; se non ci sono, l'ultima copia salvata.
  if (url.pathname.endsWith("prices.json")) {
    e.respondWith(fetch(e.request, { cache: "no-store" }).catch(() => caches.match(e.request)));
    return;
  }
  // Dalla rete quando possibile, dalla cache solo se la rete non risponde.
  e.respondWith(
    fetch(e.request)
      .then((r) => { const copy = r.clone(); caches.open(CACHE).then((c) => c.put(e.request, copy)); return r; })
      .catch(() => caches.match(e.request))
  );
});
