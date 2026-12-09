// LEXORYS — Service Worker (cache offline)

const CACHE_NAME = "lexorys-offline-v1";
const OFFLINE_URL = "/offline.html";

const PRECACHE = [
  "/",
  "/index.html",
  "/actualites.html",
  "/analyses.html",
  "/jurisprudence.html",
  "/dossiers.html",
  "/legislation.html",
  "/ressources.html",
  "/offline.html",
  "/js/i18n.js",
  "/js/ip-detect.js",
  "/js/fallbacks.js",
  "/js/app-operational.js",
  "/js/sw-register.js",
  "/js/network-errors.js",
  "/js/advanced-filters.js",
  "/js/alerts-ui.js"
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then((cache) => cache.addAll(PRECACHE))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  if (event.request.method !== "GET") return;

  event.respondWith(
    fetch(event.request)
      .then((response) => {
        if (response.ok) {
          const clone = response.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(event.request, clone));
        }
        return response;
      })
      .catch(() =>
        caches.match(event.request).then((cached) => cached || caches.match(OFFLINE_URL))
      )
  );
});
