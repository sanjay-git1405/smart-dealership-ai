document.getElementById('carForm').addEventListener('submit', function(event) {
    event.preventDefault(); 
    
    // Show the result box and set loading text
    document.getElementById('resultBox').classList.remove('hidden');
    document.getElementById('priceUsd').innerText = "Calculating...";
    document.getElementById('priceInr').innerText = "";

    fetch('http://127.0.0.1:8000/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            make: document.getElementById('make').value,
            year: document.getElementById('year').value,
            mileage: document.getElementById('mileage').value
        })
    })
    .then(response => response.json())
    .then(data => {
        // Format numbers with commas (e.g., 1,500,000)
        let formattedUSD = new Intl.NumberFormat('en-US').format(data.price_usd);
        let formattedINR = new Intl.NumberFormat('en-IN').format(data.price_inr);

        document.getElementById('priceUsd').innerText = "$" + formattedUSD;
        document.getElementById('priceInr').innerText = "₹" + formattedINR;
    })
    .catch(error => {
        document.getElementById('priceUsd').innerText = "Error";
        document.getElementById('priceUsd').style.color = "red";
    });
});