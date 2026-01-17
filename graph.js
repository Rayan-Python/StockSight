console.log("graph.js loaded!");

window.addEventListener('DOMContentLoaded', async () => {
    const ticker = localStorage.getItem('ticker') || 'AAPL';
    const priceType = localStorage.getItem('priceType') || 'close';
    const graphType = localStorage.getItem('graphType') || 'line';
    const startDate = localStorage.getItem('startDate') || '2024-01-01';
    const endDate = localStorage.getItem('endDate') || '2025-01-01';

    console.log("Loading chart with:", ticker, startDate, endDate);

    try {
        const response = await fetch("/get_response", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({
                ticker,
                price_type: priceType,
                graph_type: graphType,
                start_date: startDate,
                end_date: endDate
            })
        });
        const data = await response.json();
        const aiBox = document.getElementById('ai-response');
        if (aiBox) aiBox.textContent = data.ai_response;
    } catch(error) {
        console.error("AI error:", error);
    }

    const chartImg = document.getElementById('stockChart');
    if (chartImg) {
        const chartUrl = `/stock_chart.png?ticker=${ticker}&start_date=${startDate}&end_date=${endDate}&t=${Date.now()}`;
        console.log("Setting chart to:", chartUrl);
        chartImg.src = chartUrl;
    } else {
        console.warn("Chart img element not found!");
    }
});