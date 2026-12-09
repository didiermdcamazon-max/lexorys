// LEXORYS — Protection CSRF

function generateCSRFToken() {
  const token = crypto.randomUUID();
  sessionStorage.setItem("csrf_token", token);
  return token;
}

function getCSRFToken() {
  let token = sessionStorage.getItem("csrf_token");
  if (!token) token = generateCSRFToken();
  return token;
}

function validateCSRFToken(token) {
  const saved = sessionStorage.getItem("csrf_token");
  return token && token === saved;
}

function addCSRFToForm(form) {
  if (!form) return;
  let input = form.querySelector('input[name="csrf_token"]');
  if (!input) {
    input = document.createElement("input");
    input.type = "hidden";
    input.name = "csrf_token";
    form.appendChild(input);
  }
  input.value = getCSRFToken();
}

function addCSRFHeader(headers = {}) {
  return { ...headers, "X-CSRF-Token": getCSRFToken() };
}

document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("form").forEach(addCSRFToForm);
});

window.LEXORYS_CSRF = { generateCSRFToken, getCSRFToken, validateCSRFToken, addCSRFToForm, addCSRFHeader };
