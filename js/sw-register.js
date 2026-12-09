// LEXORYS — Enregistrement du Service Worker

if ("serviceWorker" in navigator) {
  window.addEventListener("load", () => {
    navigator.serviceWorker.register("/sw.js")
      .then(() => console.log("Service Worker enregistré"))
      .catch((err) => console.warn("Service Worker non enregistré", err));
  });
}
