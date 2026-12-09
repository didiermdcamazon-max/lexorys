// LEXORYS — Interface alertes de jurisprudence

function renderAlertForm(containerId) {
  const el = document.getElementById(containerId);
  if (!el) return;
  el.innerHTML = `
    <form id="alert-form" style="background:white;padding:20px;border-radius:10px;">
      <h3>Créer une alerte jurisprudence</h3>
      <input type="text" id="alert-query" placeholder="Mots-clés (ex. RGPD)" required style="width:100%;padding:10px;margin:8px 0;">
      <div>
        <label><input type="checkbox" value="FR" checked> France</label>
        <label><input type="checkbox" value="LU" checked> Luxembourg</label>
        <label><input type="checkbox" value="CH" checked> Suisse</label>
        <label><input type="checkbox" value="MG" checked> Madagascar</label>
        <label><input type="checkbox" value="MC" checked> Monaco</label>
        <label><input type="checkbox" value="MA" checked> Maroc</label>
      </div>
      <select id="alert-freq" style="margin:8px 0;padding:8px;">
        <option value="daily">Quotidienne</option>
        <option value="weekly">Hebdomadaire</option>
        <option value="realtime">Temps réel</option>
      </select>
      <button type="submit" style="background:#C9A227;color:#0B1F3B;padding:10px 16px;border:none;border-radius:6px;font-weight:700;">Créer l'alerte</button>
    </form>
    <div id="alert-list" style="margin-top:16px;"></div>
  `;

  document.getElementById("alert-form").onsubmit = (e) => {
    e.preventDefault();
    const query = document.getElementById("alert-query").value;
    const countries = [...document.querySelectorAll("#alert-form input:checked")].map(c => c.value);
    const freq = document.getElementById("alert-freq").value;
    const list = document.getElementById("alert-list");
    list.innerHTML += `<div style="padding:8px;background:#f0f0f0;margin:4px 0;border-radius:4px;">Alerte créée : « ${query} » · ${countries.join(", ")} · ${freq}</div>`;
    e.target.reset();
  };
}

document.addEventListener("DOMContentLoaded", () => renderAlertForm("alert-container"));
