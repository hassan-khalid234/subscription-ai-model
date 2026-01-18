const API = "http://127.0.0.1:8000";

document.getElementById("subForm").addEventListener("submit", async e => {
    e.preventDefault();

    const data = {
        name: name.value,
        cost: Number(cost.value),
        frequency: frequency.value,
        last_used: last_used.value,
        category: category.value
    };

    await fetch(`${API}/subscriptions`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    });

    alert("Subscription Added");
});

async function getSuggestions() {
    const res = await fetch(`${API}/ai-suggestions`);
    const data = await res.json();
    document.getElementById("aiResult").innerText = data.suggestions;
}
