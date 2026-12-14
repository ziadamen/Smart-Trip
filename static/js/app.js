let mapInstance = null;
const form = document.getElementById("planner-form");
const resultsSection = document.getElementById("results");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const categories = [...document.querySelectorAll(".category-list input:checked")].map(x => x.value);
  const payload = {
    city: document.getElementById("city").value,
    budget: Number(document.getElementById("budget").value),
    available_time: Number(document.getElementById("hours").value),
    categories,
    strategy: document.getElementById("strategy").value
  };
  const button = form.querySelector("button");
  button.disabled = true;
  button.innerHTML = "Optimizing your trip…";
  try {
    const response = await fetch("/api/plan", {
      method: "POST", headers: {"Content-Type":"application/json"}, body: JSON.stringify(payload)
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Could not generate itinerary.");
    renderResults(data);
  } catch (err) {
    alert(err.message);
  } finally {
    button.disabled = false;
    button.innerHTML = 'Generate my trip <span>✦</span>';
  }
});

function metric(label, value) {
  return `<div class="metric"><small>${label}</small><b>${value}</b></div>`;
}
function renderResults(data) {
  resultsSection.hidden = false;
  document.getElementById("result-subtitle").textContent = `${data.city} · Budget ${data.budget} EGP · ${data.available_time} available hours`;
  const chosen = data.backtracking || data.greedy;
  const cards = document.getElementById("result-cards");
  cards.innerHTML = [
    metric("ATTRACTIONS SELECTED", chosen.selected_attractions.length),
    metric("TOTAL ENTRY COST", `${chosen.total_cost} EGP`),
    metric("VISIT DURATION", `${chosen.total_time} hrs`),
    metric("TOTAL ATTRACTION VALUE", chosen.total_score)
  ].join("");
  const comparison = document.getElementById("comparison");
  const entries = [];
  if (data.greedy) entries.push(["Greedy", data.greedy]);
  if (data.backtracking) entries.push(["Backtracking", data.backtracking]);
  comparison.innerHTML = `<h3>Algorithm comparison</h3><p class="form-note">Both algorithms receive the same attractions and constraints. Execution time is measured during this request.</p>
    <table><thead><tr><th>Metric</th>${entries.map(e=>`<th>${e[0]}</th>`).join("")}</tr></thead><tbody>
    ${[
      ["Selected attractions", x=>x.selected_attractions.length],
      ["Total cost", x=>`${x.total_cost} EGP`],
      ["Total visit time", x=>`${x.total_time} hrs`],
      ["Total value score", x=>x.total_score],
      ["Execution time", x=>`${x.execution_time_ms} ms`],
      ["Explored states", x=>x.explored_states],
      ["Search complete / optimal", x=>x.is_optimal ? "Yes" : "No — state limit reached"]
    ].map(([label,fn])=>`<tr><td>${label}</td>${entries.map(e=>`<td>${fn(e[1])}</td>`).join("")}</tr>`).join("")}
    </tbody></table>
    <p class="form-note">Backtracking is guaranteed optimal only when its search completes. Greedy is a fast heuristic and is not guaranteed to find the global optimum.</p>
    <h3 style="margin-top:24px">Selected itinerary</h3>
    <ol>${chosen.selected_attractions.map(a=>`<li><b>${a.name}</b> — ${a.cost} EGP · ${a.duration} hrs · value ${a.value}/10</li>`).join("") || "<li>No attractions fit the selected constraints.</li>"}</ol>`;
  drawMap(chosen.selected_attractions);
  resultsSection.scrollIntoView({behavior:"smooth"});
}
function drawMap(items) {
  if (mapInstance) mapInstance.remove();
  mapInstance = L.map("map").setView(items.length ? [items[0].latitude, items[0].longitude] : [30.05,31.23], 12);
  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
  }).addTo(mapInstance);
  const points = [];
  items.forEach((a, i) => {
    const point = [a.latitude, a.longitude];
    points.push(point);
    L.marker(point).addTo(mapInstance).bindPopup(`<b>${i+1}. ${a.name}</b><br>${a.cost} EGP · ${a.duration} hrs`);
  });
  if (points.length > 1) L.polyline(points, {color:"#0d9488", weight:4, opacity:.8, dashArray:"7 8"}).addTo(mapInstance);
  if (points.length) mapInstance.fitBounds(points, {padding:[35,35]});
}
document.getElementById("new-plan").addEventListener("click", () => {
  document.getElementById("planner").scrollIntoView({behavior:"smooth"});
});
const cityFilter = document.getElementById("city");
cityFilter.addEventListener("change", () => {
  document.querySelectorAll(".attraction-card").forEach(card => {
    card.style.display = card.dataset.city === cityFilter.value ? "" : "none";
  });
});
cityFilter.dispatchEvent(new Event("change"));
