const VERSION = "v1";
const CACHE = "mandarin-cards-" + VERSION;
const SHELL = ["./", "index.html", "style.css", "app.js", "manifest.webmanifest",
  "icons/icon-192.png", "icons/icon-512.png", "icons/apple-touch-icon.png", "data/index.json"];

self.addEventListener("install", event => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    await cache.addAll(SHELL);
    try {
      const idx = await (await fetch("data/index.json", { cache: "no-cache" })).json();
      await cache.addAll(idx.sets.map(s => "data/" + s.file));
    } catch (e) {}
    await self.skipWaiting();
  })());
});

self.addEventListener("activate", event => {
  event.waitUntil((async () => {
    for (const key of await caches.keys()) if (key.startsWith("mandarin-cards-") && key !== CACHE) await caches.delete(key);
    await self.clients.claim();
  })());
});

function timeout(ms) { return new Promise((_, reject) => setTimeout(() => reject(new Error("timeout")), ms)); }

self.addEventListener("fetch", event => {
  const request = event.request;
  if (request.method !== "GET") return;
  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;

  event.respondWith((async () => {
    const cache = await caches.open(CACHE);
    try {
      const response = await Promise.race([fetch(request), timeout(4000)]);
      if (response && response.ok) cache.put(request, response.clone());
      return response;
    } catch (e) {
      const hit = await cache.match(request, { ignoreSearch: true })
        || (request.mode === "navigate" ? await cache.match("index.html") : null);
      return hit || new Response("Offline and not saved yet.", { status: 503 });
    }
  })());
});
