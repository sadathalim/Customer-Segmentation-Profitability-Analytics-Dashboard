
let charts = [];

async function readJson(path) {
  const response = await fetch(path + "?v=1");
  if (!response.ok) {
    throw new Error("Unable to load " + path);
  }
  return response.json();
}

function formatMoney(value) {
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: "USD",
    maximumFractionDigits: 0
  }).format(Number(value || 0));
}

function formatNumber(value) {
  return new Intl.NumberFormat("en-US", {
    maximumFractionDigits: 0
  }).format(Number(value || 0));
}

function shortMoney(value) {
  const number = Number(value || 0);
  if (Math.abs(number) >= 1000000) {
    return (number / 1000000).toFixed(1) + "M";
  }
  if (Math.abs(number) >= 1000) {
    return (number / 1000).toFixed(1) + "K";
  }
  return formatNumber(number);
}

function clearCharts() {
  charts.forEach((chart) => chart.destroy());
  charts = [];
}

function setSummary(summary) {
  document.getElementById("customerCount").textContent = formatNumber(summary.customer_count);
  document.getElementById("totalRevenue").textContent = formatMoney(summary.total_revenue);
  document.getElementById("totalProfit").textContent = formatMoney(summary.total_profit);
  document.getElementById("atRiskCount").textContent = formatNumber(summary.at_risk_count);
  document.getElementById("highValueCount").textContent = formatNumber(summary.high_value_count);
}

function setQuality(rows) {
  const container = document.getElementById("qualitySummary");
  container.innerHTML = "";
  rows.forEach((row) => {
    const item = document.createElement("div");
    item.className = "quality-row";
    item.innerHTML = `
      <div class="quality-label">${row.check_name}</div>
      <div class="quality-status">${row.status} (${row.issue_count})</div>
    `;
    container.appendChild(item);
  });
}

function fillTopCustomers(rows) {
  const body = document.getElementById("topCustomerBody");
  body.innerHTML = "";
  rows.slice(0, 10).forEach((row) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${row.customer_name}</td>
      <td>${row.branch}</td>
      <td>${row.customer_segment}</td>
      <td>${formatMoney(row.annual_revenue)}</td>
      <td>${formatMoney(row.annual_profit)}</td>
      <td>${Number(row.profit_margin_pct).toFixed(1)}%</td>
    `;
    body.appendChild(tr);
  });
}

function fillRiskCustomers(rows) {
  const body = document.getElementById("riskCustomerBody");
  body.innerHTML = "";
  rows.slice(0, 10).forEach((row) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${row.customer_name}</td>
      <td>${row.branch}</td>
      <td>${row.customer_segment}</td>
      <td>${row.credit_score}</td>
      <td>${(Number(row.utilization_rate) * 100).toFixed(1)}%</td>
      <td>${row.delinquency_days} days</td>
      <td>${formatMoney(row.annual_profit)}</td>
    `;
    body.appendChild(tr);
  });
}

function commonChartOptions() {
  return {
    responsive: true,
    maintainAspectRatio: false,
    animation: false,
    plugins: {
      legend: {
        labels: {
          color: "#f8fafc"
        }
      }
    },
    scales: {
      x: {
        ticks: { color: "#dbe7f4" },
        grid: { color: "rgba(255,255,255,0.05)" }
      },
      y: {
        ticks: { color: "#dbe7f4" },
        grid: { color: "rgba(255,255,255,0.06)" }
      }
    }
  };
}

function buildMonthlyProfitChart(rows) {
  const sortedRows = [...rows].sort((a, b) => a.year_month.localeCompare(b.year_month));
  const options = commonChartOptions();
  options.scales.y.ticks.callback = function(value) {
    return shortMoney(value);
  };
  const chart = new Chart(document.getElementById("monthlyProfitChart"), {
    type: "line",
    data: {
      labels: sortedRows.map((row) => row.year_month),
      datasets: [
        {
          label: "Monthly Profit",
          data: sortedRows.map((row) => Number(row.total_profit)),
          borderColor: "#38bdf8",
          backgroundColor: "rgba(56, 189, 248, 0.2)",
          fill: true,
          tension: 0.35,
          pointRadius: 4
        }
      ]
    },
    options
  });
  charts.push(chart);
}

function buildSegmentMixChart(rows) {
  const chart = new Chart(document.getElementById("segmentMixChart"), {
    type: "doughnut",
    data: {
      labels: rows.map((row) => row.customer_segment),
      datasets: [
        {
          data: rows.map((row) => Number(row.customer_count)),
          backgroundColor: ["#38bdf8", "#a78bfa", "#34d399", "#f59e0b"],
          borderWidth: 0
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      cutout: "58%",
      plugins: {
        legend: {
          position: "top",
          labels: { color: "#f8fafc" }
        }
      }
    }
  });
  charts.push(chart);
}

function buildSegmentProfitChart(rows) {
  const options = commonChartOptions();
  options.plugins.legend.display = false;
  options.scales.y.ticks.callback = function(value) {
    return shortMoney(value);
  };
  const chart = new Chart(document.getElementById("segmentProfitChart"), {
    type: "bar",
    data: {
      labels: rows.map((row) => row.customer_segment),
      datasets: [
        {
          data: rows.map((row) => Number(row.total_profit)),
          backgroundColor: "#34d399",
          borderRadius: 8
        }
      ]
    },
    options
  });
  charts.push(chart);
}

function buildBranchProfitChart(rows) {
  const sortedRows = [...rows].sort((a, b) => Number(b.total_profit) - Number(a.total_profit));
  const options = commonChartOptions();
  options.indexAxis = "y";
  options.plugins.legend.display = false;
  options.scales.x.ticks.callback = function(value) {
    return shortMoney(value);
  };
  const chart = new Chart(document.getElementById("branchProfitChart"), {
    type: "bar",
    data: {
      labels: sortedRows.map((row) => row.branch),
      datasets: [
        {
          data: sortedRows.map((row) => Number(row.total_profit)),
          backgroundColor: "#f59e0b",
          borderRadius: 8
        }
      ]
    },
    options
  });
  charts.push(chart);
}

async function loadDashboard() {
  try {
    clearCharts();
    const [
      summary,
      segmentSummary,
      branchSummary,
      topCustomers,
      riskCustomers,
      monthlyProfitability,
      qualityReport
    ] = await Promise.all([
      readJson("data/summary.json"),
      readJson("data/segment_summary.json"),
      readJson("data/branch_summary.json"),
      readJson("data/top_customers.json"),
      readJson("data/risk_customers.json"),
      readJson("data/monthly_profitability.json"),
      readJson("data/quality_report.json")
    ]);

    setSummary(summary);
    setQuality(qualityReport);
    fillTopCustomers(topCustomers);
    fillRiskCustomers(riskCustomers);

    buildMonthlyProfitChart(monthlyProfitability);
    buildSegmentMixChart(segmentSummary);
    buildSegmentProfitChart(segmentSummary);
    buildBranchProfitChart(branchSummary);
  } catch (error) {
    console.error(error);
    document.body.innerHTML = `
      <div style="padding:40px;color:white;font-family:Arial,Helvetica,sans-serif;">
        <h2>Dashboard could not load</h2>
        <p>${error.message}</p>
      </div>
    `;
  }
}

loadDashboard();
