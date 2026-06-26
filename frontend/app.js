// Frontend mantığı — fetch ile NutriCheck API'sini çağırır, sonucu render eder.
// Harici bağımlılık yok, build step yok.

const queryInput = document.getElementById("query");
const runBtn = document.getElementById("run-btn");
const resultBox = document.getElementById("result");

function showResult(text, isError = false) {
  resultBox.textContent = text;
  resultBox.className = "show" + (isError ? " error" : "");
}

function showResultHTML(html) {
  resultBox.innerHTML = html;
  resultBox.className = "show";
}

function formatNutriments(nutriments) {
  if (!nutriments) return ""
  const rows = Object.entries(nutriments).map(
    ([key, value]) => `<div><strong>${key}:</strong> ${value}</div>`
  )
  return `<div class="nutri-details"><h3>Ham Besin Değerleri</h3>${rows.join("")}</div>`
}

async function run() {
  const barcode = queryInput.value.trim();
  if (!barcode) {
    showResult("Lütfen bir barkod numarası girin.", true);
    return;
  }

  runBtn.disabled = true;
  showResult("Çalışıyor...");

  try {
    const res = await fetch("/nutri-check", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ barcode }),
    });

    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      showResult(err.detail || `Hata: ${res.status}`, true);
      return;
    }

    const data = await res.json();
    let html = `
      <div class="result-header">
        <h2>${data.product_name}</h2>
        <p><strong>Nutri-Score:</strong> ${data.nutri_score ?? "Bilinmiyor"}</p>
      </div>
      <div class="result-summary">${data.health_summary}</div>
    `;

    if (data.raw_nutriments) {
      html += formatNutriments(data.raw_nutriments);
    }

    if (data.source_url) {
      html += `<div class="source">Kaynak: <a href="${data.source_url}" target="_blank" rel="noopener">Open Food Facts</a></div>`;
    }

    showResultHTML(html);
  } catch (e) {
    showResult("Ağ hatası: " + e.message, true);
  } finally {
    runBtn.disabled = false;
  }
}

runBtn.addEventListener("click", run);
queryInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter") run();
});
