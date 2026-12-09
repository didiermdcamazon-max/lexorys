// LEXORYS — Protection XSS

function escapeHTML(str) {
  if (typeof str !== "string") return "";
  return str
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#039;");
}

function sanitizeInput(input) {
  if (typeof input !== "string") return "";
  return input
    .replace(/<script\b[^<]*(?:(?!<\/script>)<[^<]*)*<\/script>/gi, "")
    .replace(/on\w+\s*=/gi, "")
    .replace(/javascript:/gi, "")
    .trim();
}

function safeSetText(element, text) {
  if (!element) return;
  element.textContent = text;
}

function safeSetHTML(element, html) {
  if (!element) return;
  element.innerHTML = escapeHTML(html);
}

function createSafeElement(tag, text, attrs = {}) {
  const el = document.createElement(tag);
  el.textContent = text;
  Object.entries(attrs).forEach(([k, v]) => {
    if (k.startsWith("on")) return;
    el.setAttribute(k, escapeHTML(String(v)));
  });
  return el;
}

window.LEXORYS_XSS = { escapeHTML, sanitizeInput, safeSetText, safeSetHTML, createSafeElement };
