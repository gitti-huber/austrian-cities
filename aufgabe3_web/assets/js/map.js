let map;
let geoLayer;
let markerLayer;
let cityRecords = [];
let municipalityGeoJson;

function normalizeName(value) {
  return String(value || "")
    .normalize("NFD")
    .replace(/[̀-ͯ]/g, "")
    .replace(/ß/g, "ss")
    .replace(/\s+/g, " ")
    .trim()
    .toLowerCase();
}

function centroidFromCoordinates(coords) {
  const points = [];
  const collect = (arr) => {
    if (!Array.isArray(arr)) return;
    if (typeof arr[0] === "number" && typeof arr[1] === "number") {
      points.push(arr);
      return;
    }
    arr.forEach(collect);
  };
  collect(coords);
  if (!points.length) return null;
  const sum = points.reduce((acc, point) => ({ lat: acc.lat + point[1], lng: acc.lng + point[0] }), { lat: 0, lng: 0 });
  return [sum.lat / points.length, sum.lng / points.length];
}

function updateStatus(text, className = "") {
  const el = document.getElementById("mapStatus");
  el.textContent = text;
  el.className = className || "muted";
}

function updateRangeLabels() {
  document.getElementById("popFilterValue").textContent = Number(document.getElementById("popFilter").value).toLocaleString("de-AT");
  document.getElementById("growthFilterValue").textContent = Number(document.getElementById("growthFilter").value).toLocaleString("de-AT");
}

function buildLookup() {
  const mapByName = new Map();
  cityRecords.forEach(record => mapByName.set(normalizeName(record.Stadt), record));
  return mapByName;
}

function filteredRecords() {
  const stateValue = document.getElementById("stateFilter").value;
  const searchValue = normalizeName(document.getElementById("citySearch").value);
  const popMin = Number(document.getElementById("popFilter").value);
  const growthMin = Number(document.getElementById("growthFilter").value);
  const onlyGrowing = document.getElementById("onlyGrowing").checked;

  return cityRecords.filter(record => {
    const stateOk = !stateValue || record.Bundesland === stateValue;
    const searchOk = !searchValue || normalizeName(record.Stadt).includes(searchValue);
    const popOk = Number(record["POPREG 2025"]) >= popMin;
    const growthOk = Number(record["Wachstum_abs_2001_2025"]) >= growthMin;
    const growingOk = !onlyGrowing || Number(record["POPREG 2025"]) > Number(record["VZ 2001"]);
    return stateOk && searchOk && popOk && growthOk && growingOk;
  });
}

function popupHtml(record) {
  return `
    <strong>${record.Stadt}</strong><br>
    Bezirk: ${record.Bezirk}<br>
    Bundesland: ${record.Bundesland}<br>
    Markt seit: ${record["Markt seit"] || "–"}<br>
    Stadt seit: ${record["Stadt seit"] || "–"}<br>
    VZ 2001: ${Number(record["VZ 2001"]).toLocaleString("de-AT")}<br>
    RZ 2011: ${Number(record["RZ 2011"]).toLocaleString("de-AT")}<br>
    POPREG 2025: ${Number(record["POPREG 2025"]).toLocaleString("de-AT")}<br>
    Wachstum 2001–2011: ${Number(record["Wachstum_abs_2001_2011"]).toLocaleString("de-AT")}<br>
    Wachstum 2011–2025: ${Number(record["Wachstum_abs_2011_2025"]).toLocaleString("de-AT")}<br>
    Wachstum 2001–2025: ${Number(record["Wachstum_abs_2001_2025"]).toLocaleString("de-AT")}<br>
    Wachstum % 2001–2011: ${record["Wachstum_pct_2001_2011"]}%<br>
    Wachstum % 2011–2025: ${record["Wachstum_pct_2011_2025"]}%<br>
    Wachstum % 2001–2025: ${record["Wachstum_pct_2001_2025"]}%
  `;
}

function renderMap() {
  const lookup = buildLookup();
  const active = filteredRecords();
  const activeNames = new Set(active.map(record => normalizeName(record.Stadt)));

  if (geoLayer) geoLayer.remove();
  if (markerLayer) markerLayer.remove();

  geoLayer = L.geoJSON(municipalityGeoJson, {
    filter: feature => activeNames.has(normalizeName(feature.properties?.name)),
    style: () => ({
      color: "#2c5b92",
      weight: 2,
      fillColor: "#bcd0ea",
      fillOpacity: 0.25
    }),
    onEachFeature: (feature, layer) => {
      const record = lookup.get(normalizeName(feature.properties?.name));
      if (record) layer.bindPopup(popupHtml(record));
    }
  }).addTo(map);

  markerLayer = L.layerGroup();
  active.forEach(record => {
    const feature = municipalityGeoJson.features.find(item => normalizeName(item.properties?.name) === normalizeName(record.Stadt));
    if (!feature) return;
    const center = centroidFromCoordinates(feature.geometry?.coordinates);
    if (!center) return;
    const growing = Number(record["POPREG 2025"]) > Number(record["VZ 2001"]);
    L.circleMarker(center, {
      radius: 6,
      color: growing ? "#2c8b57" : "#2c5b92",
      weight: 2,
      fillColor: growing ? "#2c8b57" : "#2c5b92",
      fillOpacity: 0.95
    }).bindPopup(popupHtml(record)).addTo(markerLayer);
  });
  markerLayer.addTo(map);

  const bounds = geoLayer.getBounds();
  if (bounds.isValid()) map.fitBounds(bounds.pad(0.08));
  updateStatus(`${active.length} Städte werden aktuell auf der Karte angezeigt.`, "status-ok");
}

async function loadMapData() {
  const [recordsResponse, geoResponse] = await Promise.all([
    fetch("assets/data/cities_austria_map.json"),
    fetch("assets/geo/gemeinden_999_geo.json")
  ]);
  if (!recordsResponse.ok || !geoResponse.ok) throw new Error("Karten- oder Städtedaten konnten nicht geladen werden.");
  cityRecords = await recordsResponse.json();
  municipalityGeoJson = await geoResponse.json();
}

function fillStateFilter() {
  const select = document.getElementById("stateFilter");
  const states = [...new Set(cityRecords.map(record => record.Bundesland))].sort();
  states.forEach(state => {
    const option = document.createElement("option");
    option.value = state;
    option.textContent = state;
    select.appendChild(option);
  });
}

window.addEventListener("DOMContentLoaded", async () => {
  map = L.map("map", { scrollWheelZoom: true }).setView([47.6, 14.2], 7);
  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 18,
    attribution: '&copy; OpenStreetMap-Mitwirkende'
  }).addTo(map);

  updateRangeLabels();
  try {
    await loadMapData();
    fillStateFilter();
    renderMap();
  } catch (error) {
    updateStatus(error.message, "status-warn");
  }

  document.getElementById("applyMapFilter").addEventListener("click", renderMap);
  document.getElementById("citySearch").addEventListener("keydown", (event) => {
  if (event.key === "Enter") {
    event.preventDefault();
    renderMap();
  }
});

document.getElementById("stateFilter").addEventListener("change", renderMap);

  document.getElementById("resetMapFilter").addEventListener("click", () => {
    document.getElementById("stateFilter").value = "";
    document.getElementById("citySearch").value = "";
    document.getElementById("popFilter").value = 0;
    document.getElementById("growthFilter").value = -20000;
    document.getElementById("onlyGrowing").checked = false;
    updateRangeLabels();
    renderMap();
  });
  document.getElementById("popFilter").addEventListener("input", updateRangeLabels);
  document.getElementById("growthFilter").addEventListener("input", updateRangeLabels);
});