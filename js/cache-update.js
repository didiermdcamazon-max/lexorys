// LEXORYS — Gestion des mises à jour du cache

function checkForUpdates() {
  if (!("serviceWorker" in navigator)) return;

  navigator.serviceWorker.ready.then((registration) => {
    registration.update();

    registration.addEventListener("updatefound", () => {
      const newWorker = registration.installing;
      if (!newWorker) return;

      newWorker.addEventListener("statechange", () => {
        if (newWorker.state === "installed" && navigator.serviceWorker.controller) {
          showUpdateBanner();
        }
      });
    });
  });
}

function showUpdateBanner() {
  let banner = document.getElementById("update-banner");
  if (banner) return;

  banner = document.createElement("div");
  banner.id = "update-banner";
  banner.style.cssText = "position:fixed;bottom:16px;left:50%;transform:translateX(-50%);background:#0B1F3B;color:white;padding:12px 20px;border-radius:8px;font-size:14px;z-index:9999;display:flex;gap:12px;align-items:center;";
  banner.innerHTML = `<span>Une mise à jour est disponible</span><button id="update-btn" style="background:#C9A227;color:#0B1F3B;border:none;padding:6px 12px;border-radius:4px;font-weight:700;cursor:pointer;">Actualiser</button>`;
  document.body.appendChild(banner);

  document.getElementById("update-btn").onclick = () => {
    if (navigator.serviceWorker.controller) {
      navigator.serviceWorker.controller.postMessage({ type: "SKIP_WAITING" });
    }
    window.location.reload();
  };
}

document.addEventListener("DOMContentLoaded", checkForUpdates);
