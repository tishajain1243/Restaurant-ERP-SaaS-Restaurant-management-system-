document.addEventListener("DOMContentLoaded", function() {
    const amountInput = document.querySelector("#id_total_amount");
    const taxRate = 0.05; // 5% tax
    const displayTotal = document.createElement("p");
    amountInput.parentNode.appendChild(displayTotal);

    amountInput.addEventListener("input", function() {
        let amount = parseFloat(amountInput.value) || 0;
        let total = amount + (amount * taxRate);
        displayTotal.textContent = "Total with Tax: ₹" + total.toFixed(2);
    });
});