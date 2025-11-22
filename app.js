document.getElementById('loanForm').addEventListener('submit', async function (e) {
    e.preventDefault();

    // Read user input
    const income = parseFloat(document.getElementById('income').value);
    const creditScore = parseInt(document.getElementById('creditScore').value);
    const loanAmount = parseFloat(document.getElementById('loanAmount').value);

    // Show loading text
    const predictionText = document.getElementById('predictionText');
    predictionText.textContent = "⏳ Predicting...";
    predictionText.style.color = "#333";

    try {
        // Send data to backend API
        const response = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                no_of_dependents: 2,
                education: 1,
                self_employed: 1,
                income_annum: income,
                loan_amount: loanAmount,
                loan_term: 10,
                cibil_score: creditScore,
                residential_assets_value: 1000000,
                commercial_assets_value: 500000,
                luxury_assets_value: 200000,
                bank_asset_value: 150000
            })
        });

        const data = await response.json();

        const resultDiv = document.getElementById('result');
        resultDiv.classList.remove("hidden");

        // Display prediction
        if (data.approved) {
            predictionText.textContent = "🎉 Loan Approved!";
            predictionText.style.color = "#28a745";
            launchConfetti();
        } else {
            predictionText.textContent = "❌ Loan Not Approved";
            predictionText.style.color = "#dc3545";
        }

    } catch (error) {
        console.error("API Error:", error);
        alert("❌ Backend not reachable. Make sure app.py is running!");
    }
});

