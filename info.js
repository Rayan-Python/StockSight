const ticker = localStorage.getItem('ticker') || "No ticker selected";
document.getElementById('displayTicker').textContent = ticker;

document.getElementById('submit-info').addEventListener('click', function() {

    const priceType = document.getElementById('price_type').value;
    const graphType = document.getElementById('graph_type').value;
    const startDate = document.getElementById('starting_date').value;
    const endDate = document.getElementById('ending_date').value;

    // Validation
    if (!priceType || !graphType || !startDate || !endDate) {
        alert("Please fill out all fields");
        return;
    }

    if (new Date(startDate) > new Date(endDate)) {
        alert("Start date must be before end date");
        return;
    }

    // Save inputs to localStorage
    localStorage.setItem('priceType', priceType);
    localStorage.setItem('graphType', graphType);
    localStorage.setItem('startDate', startDate);
    localStorage.setItem('endDate', endDate);

    console.log("Ticker: ", ticker);
    console.log("Price Type: ", priceType);
    console.log("Graph Type: ", graphType);
    console.log("Start Date: ", startDate);
    console.log("End Date: ", endDate);

    // Go to graph page
    window.location.href = "/graph";

});
