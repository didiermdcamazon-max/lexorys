// LEXORYS — Notifications multi-pays (frontend)

const NOTIFICATION_TYPES = {
  decision: "Nouvelle décision",
  alert: "Alerte réglementaire",
  archive: "Capture Wayback",
  quarantine: "Revue quarantaine"
};

function createNotification(type, title, body, jurisdiction = "FR") {
  return {
    id: crypto.randomUUID(),
    type,
    title,
    body,
    jurisdiction,
    read: false,
    created_at: new Date().toISOString()
  };
}

function renderNotifications(containerId, notifications) {
  const el = document.getElementById(containerId);
  if (!el) return;
  el.innerHTML = notifications.map(n => `
    <div class="notif" data-jurisdiction="${n.jurisdiction}" data-read="${n.read}">
      <strong>${NOTIFICATION_TYPES[n.type] || n.type}</strong> · ${n.jurisdiction}
      <div>${n.title}</div>
      <small>${n.body || ""}</small>
    </div>
  `).join("");
}
