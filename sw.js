// LEXORYS — Service Worker configuré (Workbox)

importScripts("https://storage.googleapis.com/workbox-cdn/releases/7.0.0/workbox-sw.js");

if (workbox) {
  workbox.setConfig({ debug: false });

  workbox.precaching.precacheAndRoute([
    { url: "/", revision: "2" },
    { url: "/index.html", revision: "2" },
    { url: "/actualites.html", revision: "2" },
    { url: "/analyses.html", revision: "2" },
    { url: "/jurisprudence.html", revision: "2" },
    { url: "/dossiers.html", revision: "2" },
    { url: "/legislation.html", revision: "2" },
    { url: "/ressources.html", revision: "2" },
    { url: "/offline.html", revision: "2" }
  ]);

  workbox.routing.registerRoute(
    ({ request }) => request.destination === "document",
    new workbox.strategies.NetworkFirst({
      cacheName: "lexorys-pages",
      plugins: [new workbox.expiration.ExpirationPlugin({ maxEntries: 40, maxAgeSeconds: 7 * 24 * 60 * 60 })]
    })
  );

  workbox.routing.registerRoute(
    ({ request }) => ["script", "style"].includes(request.destination),
    new workbox.strategies.StaleWhileRevalidate({ cacheName: "lexorys-assets" })
  );

  workbox.routing.registerRoute(
    ({ request }) => request.destination === "image",
    new workbox.strategies.CacheFirst({
      cacheName: "lexorys-images",
      plugins: [new workbox.expiration.ExpirationPlugin({ maxEntries: 80, maxAgeSeconds: 30 * 24 * 60 * 60 })]
    })
  );

  workbox.routing.setCatchHandler(async ({ event }) => {
    if (event.request.destination === "document") {
      return caches.match("/offline.html");
    }
    return Response.error();
  });

  self.addEventListener("message", (event) => {
    if (event.data?.type === "SKIP_WAITING") self.skipWaiting();
  });

  self.addEventListener("activate", (event) => {
    event.waitUntil(self.clients.claim());
  });

} else {
  console.warn("Workbox non chargé");
}
