// LEXORYS — Gestion des erreurs réseau

const NETWORK_ERRORS = {
  TIMEOUT: "Délai dépassé",
  OFFLINE: "Vous êtes hors ligne",
  SERVER: "Erreur serveur",
  UNKNOWN: "Erreur réseau"
};

async function fetchWithRetry(url, options = {}, retries = 2) {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), options.timeout || 8000);

  try {
    const res = await fetch(url, { ...options, signal: controller.signal });
    clearTimeout(timeout);
    if (!res.ok) throw new Error(NETWORK_ERRORS.SERVER);
    return res;
  } catch (err) {
    clearTimeout(timeout);
    if (retries > 0 && !err.name?.includes("Abort")) {
      await new Promise(r => setTimeout(r, 1000));
      return fetchWithRetry(url, options, retries - 1);
    }
    throw classifyError(err);
  }
}

function classifyError(err) {
  if (!navigator.onLine) return new Error(NETWORK_ERRORS.OFFLINE);
  if (err.name === "AbortError") return new Error(NETWORK_ERRORS.TIMEOUT);
  return new Error(err.message || NETWORK_ERRORS.UNKNOWN);
}

function showNetworkError(message) {
  let banner = document.getElementById("network-error");
  if (!banner) {
    banner = document.createElement("div");
    banner.id = "network-error";
    banner.style.cssText = "position:fixed;top:0;left:0;right:0;background:#C8102E;color:white;padding:10px;text-align:center;z-index:9999;font-size:14px;";
    document.body.prepend(banner);
  }
  banner.textContent = message;
  setTimeout(() => banner.remove(), 5000);
}

window.addEventListener("online", () => showNetworkError("Connexion rétablie"));
window.addEventListener("offline", () => showNetworkError(NETWORK_ERRORS.OFFLINE));

window.LEXORYS_NETWORK = { fetchWithRetry, showNetworkError };
