/* BAS_MUH · İstehsalat analitikası JS (read-only).
 * Məlumatı /api/production/stats endpointindən yükləyir.
 */
(function () {
  "use strict";

  const Z = window.Zavod;
  if (!Z) return;

  const { el, chip, k, mut, fv, bildiris, saat, indi, qisaAd } = Z;
  const api = Z.apiYarat("/api/production/stats", "/login");
  const { mesaj, xetaGoster, goster, meta, bosKart, isle } = Z.ekranYarat(
    document.getElementById("mezmun") || document.body,
    null
  );

  let state = {
    period: "daily",
    brigade: "",
    date_from: "",
    date_to: "",
  };

  async function loadStats() {
    const prm = { period: state.period };
    if (state.brigade) prm.brigade = state.brigade;
    if (state.date_from) prm.date_from = state.date_from;
    if (state.date_to) prm.date_to = state.date_to;

    try {
      const d = await api("GET", "/api/production/stats?" + new URLSearchParams(prm).toString());
      renderStats(d);
      renderTable(d.by_brigade || []);
    } catch (x) {
      xetaGoster(x);
    }
  }

  function renderStats(d) {
    const o = d.overall || {};
    document.getElementById("stat-total-kg").textContent = (o.total_kg || 0).toFixed(2);
    document.getElementById("stat-tund").textContent = (o.tund_kg || 0).toFixed(2);
    document.getElementById("stat-sudlu").textContent = (o.sudlu_kg || 0).toFixed(2);
    document.getElementById("stat-ag").textContent = (o.ag_kg || 0).toFixed(2);
    document.getElementById("stat-shift-count").textContent = o.shift_count || 0;
  }

  function renderTable(brigades) {
    const body = document.getElementById("brigade-table-body");
    body.replaceChildren(
      ...brigades.map((b) => el("tr", null,
        el("td", null, el("b", null, b.brigade)),
        el("td", { class: "n" }, String(b.shift_count || 0)),
        el("td", { class: "n" }, (b.tund_kg || 0).toFixed(2)),
        el("td", { class: "n" }, (b.sudlu_kg || 0).toFixed(2)),
        el("td", { class: "n" }, (b.ag_kg || 0).toFixed(2)),
        el("td", { class: "n" }, (b.total_kg || 0).toFixed(2))
      ))
    );
    if (brigades.length === 0) {
      body.replaceChildren(el("tr", null, el("td", { colspan: 6 }, mut("Məlumat yoxdur."))));
    }
  }

  function bindFilters() {
    const selPeriod = document.getElementById("sel-period");
    const selBrigade = document.getElementById("sel-brigade");
    const inpFrom = document.getElementById("inp-date-from");
    const inpTo = document.getElementById("inp-date-to");
    const btnYukle = document.getElementById("btn-yukle");

    if (selPeriod) selPeriod.addEventListener("change", (e) => { state.period = e.target.value; loadStats(); });
    if (selBrigade) selBrigade.addEventListener("change", (e) => { state.brigade = e.target.value; loadStats(); });
    if (inpFrom) inpFrom.addEventListener("change", (e) => { state.date_from = e.target.value; loadStats(); });
    if (inpTo) inpTo.addEventListener("change", (e) => { state.date_to = e.target.value; loadStats(); });
    if (btnYukle) btnYukle.addEventListener("click", loadStats);
  }

  window.production_stats = {};

  loadStats();
  bindFilters();
})();
