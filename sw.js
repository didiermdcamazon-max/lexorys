// LEXORYS — Service Worker (gestion du cache)

const CACHE_NAME = "lexorys-v1";
const ASSETS = [
  "/",
  "/index.html",
  "/actualites.html",
  "/analyses.html",
  "/jurisprudence.html",
  "/dossiers.html",
  "/legislation.html",
  "/ressources.html",
  "/js/i18n.js",
  "/js/ip-detect.js",
  "/js/app-operational.js"
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(ASSETS))
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
});

self.addEventListener("fetch", (event) => {
  event.respondWith(
    caches.match(event.request).then((cached) => {
      return cached || fetch(event.request).then((response) => {
        if (response.ok && event.request.method === "GET") {
          const clone = response.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(event.request, clone));
        }
        return response;
      });
    })
  );
});
