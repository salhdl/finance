let priceChart, volChart;

async function runAgent() {
  const agent = document.getElementById("agent").value;
  const res = await fetch("/run-agent", {
    method: "POST",
    body: new URLSearchParams({ agent_name: agent })
  });
  const data = await res.json();

  updateCards(data);
  updateMarkdown(data.markdown);
  renderCharts(data.chart);
}

function updateCards(data) {
  document.getElementById("price").textContent = `$${data.price}`;
  document.getElementById("vol").textContent = `${data.volatility}%`;
  document.getElementById("stab").textContent = data.stability;
  document.getElementById("var").textContent = `${data.var}%`;
  document.getElementById("risk").textContent = data.risk;
}

function updateMarkdown(md) {
  document.getElementById("markdown").textContent = md;
}

function renderCharts(chartData) {
  const ctx1 = document.getElementById("priceChart");
  const ctx2 = document.getElementById("volChart");
  if (priceChart) priceChart.destroy();
  if (volChart) volChart.destroy();

  priceChart = new Chart(ctx1, {
    type: "line",
    data: {
      labels: chartData.days,
      datasets: [{
        label: "Prix ($)",
        data: chartData.prices,
        borderColor: "#0078ff",
        fill: true,
        backgroundColor: "rgba(0,120,255,0.1)",
        tension: 0.2
      }]
    },
    options: { responsive: true }
  });

  volChart = new Chart(ctx2, {
    type: "bar",
    data: {
      labels: chartData.days,
      datasets: [{
        label: "Volatilité",
        data: chartData.vols,
        backgroundColor: "rgba(234,84,85,0.6)"
      }]
    },
    options: { responsive: true }
  });
}

document.getElementById("runBtn").addEventListener("click", runAgent);
