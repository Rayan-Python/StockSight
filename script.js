console.log("script.js loaded");

function submitTicker() {
    const tickerInput = document.getElementById('ticker_symbol').value;
    const ticker = tickerInput.toUpperCase();
    const errorP = document.getElementById('error');

    if (!ticker) {
        errorP.textContent = "Invalid ticker";
        return;
    }

    const tickerPattern = /^[A-Z]{1,5}$/;

    if (!tickerPattern.test(ticker)) {
        errorP.textContent = "Invalid ticker";
        return;
    }

    localStorage.setItem('ticker', ticker);

    window.location.href = '/info';
}

document.getElementsByClassName('enter-button')[0].addEventListener('click', submitTicker);
