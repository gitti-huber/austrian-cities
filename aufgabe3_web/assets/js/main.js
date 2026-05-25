async function loadMeta() {
  const response = await fetch("assets/data/meta.json");
  if (!response.ok) throw new Error("Meta-Daten konnten nicht geladen werden.");
  return response.json();
}

function renderStats(meta) {
  const cards = [
    { title: "Städte", value: meta.city_count, note: "Datensätze aus der CSV-Datei" },
    { title: "Bundesländer", value: meta.state_count, note: "als State-Objekte modelliert" },
    { title: "Wachsende Städte", value: meta.growing_count, note: "Population 2025 größer als 2001" },
    { title: "Größte Stadt 2025", value: meta.biggest_city, note: `${meta.biggest_city_pop.toLocaleString("de-AT")} Einwohner` },
  ];

  const container = document.getElementById("statCards");
  container.innerHTML = cards.map(card => `
    <article class="panel stat-card">
      <h3>${card.title}</h3>
      <div class="stat-value">${card.value}</div>
      <p class="muted">${card.note}</p>
    </article>
  `).join("");
}

document.addEventListener("DOMContentLoaded", async () => {
  try {
    const meta = await loadMeta();
    renderStats(meta);
  } catch (error) {
    document.getElementById("statCards").innerHTML = `<div class="panel"><p>${error.message}</p></div>`;
  }
});