let records = [];
let filtered = [];

const metrics = [
  "VZ 2001",
  "RZ 2011",
  "POPREG 2025",
  "Wachstum_abs_2001_2011",
  "Wachstum_abs_2011_2025",
  "Wachstum_abs_2001_2025",
  "Wachstum_pct_2001_2011",
  "Wachstum_pct_2011_2025",
  "Wachstum_pct_2001_2025",
];

function formatNumber(value) {
  if (typeof value !== "number") return value;
  return value.toLocaleString("de-AT");
}

async function loadRecords() {
  const response = await fetch("assets/data/cities_austria_analysis.json");
  if (!response.ok) throw new Error("Die Daten konnten nicht geladen werden.");
  records = await response.json();
  filtered = [...records];
}

function fillFilters() {
  const stateSelect = document.getElementById("stateFilter");
  const states = [...new Set(records.map(r => r.Bundesland))].sort();
  states.forEach(state => {
    const option = document.createElement("option");
    option.value = state;
    option.textContent = state;
    stateSelect.appendChild(option);
  });

  const metricSelect = document.getElementById("metricSelect");
  metrics.forEach(metric => {
    const option = document.createElement("option");
    option.value = metric;
    option.textContent = metric;
    metricSelect.appendChild(option);
  });
  metricSelect.value = "POPREG 2025";
}

function updateRangeLabels() {
  document.getElementById("pop2025Value").textContent = Number(document.getElementById("pop2025Range").value).toLocaleString("de-AT");
  document.getElementById("growthValue").textContent = Number(document.getElementById("growthRange").value).toLocaleString("de-AT");
}

function applyFilters() {
  const stateValue = document.getElementById("stateFilter").value;
  const citySearch = document.getElementById("citySearch").value.trim().toLowerCase();
  const popMin = Number(document.getElementById("pop2025Range").value);
  const growthMin = Number(document.getElementById("growthRange").value);
  const onlyGrowing = document.getElementById("onlyGrowing").checked;

  filtered = records.filter(row => {
    const stateOk = !stateValue || row.Bundesland === stateValue;
    const searchOk = !citySearch || row.Stadt.toLowerCase().includes(citySearch);
    const popOk = Number(row["POPREG 2025"]) >= popMin;
    const growthOk = Number(row["Wachstum_abs_2001_2025"]) >= growthMin;
    const growingOk = !onlyGrowing || Number(row["POPREG 2025"]) > Number(row["VZ 2001"]);
    return stateOk && searchOk && popOk && growthOk && growingOk;
  });

  document.getElementById("resultInfo").textContent = `${filtered.length} Städte erfüllen die aktuellen Filter.`;
  renderChart();
  renderTable();
}

function renderChart() {
  const metric = document.getElementById("metricSelect").value;
  const sort = document.getElementById("sortSelect").value;
  const limit = Math.max(5, Number(document.getElementById("limitInput").value) || 20);
  const chartType = document.getElementById("chartType").value;

  const rows = [...filtered]
    .filter(row => Number.isFinite(Number(row[metric])))
    .sort((a, b) => sort === "desc" ? Number(b[metric]) - Number(a[metric]) : Number(a[metric]) - Number(b[metric]))
    .slice(0, limit);

  let trace;
  if (chartType === "line") {
    trace = { type: "scatter", mode: "lines+markers", x: rows.map(r => r.Stadt), y: rows.map(r => r[metric]) };
  } else if (chartType === "scatter") {
    trace = { type: "scatter", mode: "markers", x: rows.map(r => r.Stadt), y: rows.map(r => r[metric]), marker: { size: 10 } };
  } else {
    trace = { type: "bar", x: rows.map(r => r.Stadt), y: rows.map(r => r[metric]) };
  }

  Plotly.newPlot("chart", [trace], {
    title: `${Math.min(limit, rows.length)} Städte nach ${metric}`,
    paper_bgcolor: "white",
    plot_bgcolor: "white",
    margin: { t: 60, r: 24, b: 130, l: 70 },
    xaxis: { tickangle: -35 },
    yaxis: { title: metric }
  }, { responsive: true });
}

function renderTable() {
  const columns = [
    "Stadt", "Bezirk", "Bundesland", "Markt seit", "Stadt seit", "VZ 2001", "RZ 2011", "POPREG 2025",
    "Wachstum_abs_2001_2011", "Wachstum_abs_2011_2025", "Wachstum_abs_2001_2025",
    "Wachstum_pct_2001_2011", "Wachstum_pct_2011_2025", "Wachstum_pct_2001_2025"
  ];
  const thead = document.querySelector("#dataTable thead");
  const tbody = document.querySelector("#dataTable tbody");

  thead.innerHTML = `<tr>${columns.map(col => `<th>${col}</th>`).join("")}</tr>`;
  tbody.innerHTML = filtered.map(row => `
    <tr>${columns.map(col => `<td>${formatNumber(row[col]) ?? ""}</td>`).join("")}</tr>
  `).join("");
}

function resetFilters() {
  document.getElementById("stateFilter").value = "";
  document.getElementById("citySearch").value = "";
  document.getElementById("pop2025Range").value = 0;
  document.getElementById("growthRange").value = -20000;
  document.getElementById("onlyGrowing").checked = false;
  document.getElementById("limitInput").value = 20;
  document.getElementById("metricSelect").value = "POPREG 2025";
  document.getElementById("sortSelect").value = "desc";
  document.getElementById("chartType").value = "bar";
  updateRangeLabels();
  applyFilters();
}

window.addEventListener("DOMContentLoaded", async () => {
  try {
    await loadRecords();
    fillFilters();
    updateRangeLabels();
    applyFilters();
  } catch (error) {
    document.getElementById("resultInfo").textContent = error.message;
  }

  document.getElementById("applyFilter").addEventListener("click", applyFilters);
  document.getElementById("citySearch").addEventListener("keydown", (event) => {
  if (event.key === "Enter") {
    event.preventDefault();
    applyFilters();
  }
});

document.getElementById("stateFilter").addEventListener("change", applyFilters);

  document.getElementById("renderChart").addEventListener("click", renderChart);
  document.getElementById("resetFilter").addEventListener("click", resetFilters);
  document.getElementById("pop2025Range").addEventListener("input", updateRangeLabels);
  document.getElementById("growthRange").addEventListener("input", updateRangeLabels);
});