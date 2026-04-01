const BACKEND = "http://localhost:8000";
document.getElementById("scanBtn").addEventListener("click", () => {
  const s = document.getElementById("status");
  s.textContent = "Extracting media...";
  chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
    chrome.tabs.sendMessage(tabs[0].id, { action: "getMedia" }, (resp) => {
      if (!resp || !resp.url) { s.textContent = "No media found."; return; }
      s.textContent = "Running multimodal analysis...";
      fetch(`${BACKEND}/analyze`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url: resp.url, type: resp.type })
      }).then(r => r.json()).then(renderResult)
        .catch(() => s.textContent = "Backend not reachable.");
    });
  });
});
function renderResult(data) {
  document.getElementById("resultBox").style.display = "block";
  const pct = Math.round(data.trust_score * 100);
  const fill = document.getElementById("scoreFill");
  fill.style.width = pct + "%";
  fill.style.background = pct > 70 ? "#437a22" : pct > 40 ? "#da7101" : "#a12c7b";
  const v = document.getElementById("verdict");
  v.textContent = data.verdict;
  v.className = "verdict " + (pct > 70 ? "safe" : pct > 40 ? "warn" : "risky");
  document.getElementById("reasons").innerHTML = data.reasons.map(r => `<li>${r}</li>`).join("");
  document.getElementById("status").textContent = `Done — ${pct}% trust`;
}
document.getElementById("dashboardBtn").addEventListener("click", () =>
  chrome.tabs.create({ url: "http://localhost:3000" }));