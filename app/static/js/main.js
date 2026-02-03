let chartInstance = null;

async function startAnalysis() {
    const input = document.getElementById('appInput').value;
    const count = document.getElementById('countInput').value;
    
    if (!input) { alert("Mohon isi link atau ID aplikasi!"); return; }

    // UI Updates
    document.getElementById('loading').classList.remove('d-none');
    document.getElementById('resultSection').classList.add('d-none');

    try {
        const response = await fetch('/api/analyze', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ app_id: input, count: count })
        });

        const json = await response.json();

        if (json.status === 'error') {
            alert(json.message);
        } else {
            renderData(json.data);
        }

    } catch (e) {
        alert("Terjadi kesalahan koneksi.");
        console.error(e);
    } finally {
        document.getElementById('loading').classList.add('d-none');
    }
}

function renderData(data) {
    // 1. Update Stats Angka
    const stats = data.stats;
    document.getElementById('statPos').innerText = stats.Positive;
    document.getElementById('statNeg').innerText = stats.Negative;
    document.getElementById('statNeu').innerText = stats.Neutral;

    // 2. Render Chart
    const ctx = document.getElementById('sentimentChart').getContext('2d');
    if (chartInstance) chartInstance.destroy();
    
    chartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['Positif', 'Negatif', 'Netral'],
            datasets: [{
                data: [stats.Positive, stats.Negative, stats.Neutral],
                backgroundColor: ['#198754', '#dc3545', '#6c757d']
            }]
        }
    });

    // 3. Render Table
    const tbody = document.getElementById('tableBody');
    tbody.innerHTML = '';
    
    data.reviews.forEach(review => {
        let badgeClass = 'badge-neu';
        if (review.sentiment === 'Positive') badgeClass = 'badge-pos';
        if (review.sentiment === 'Negative') badgeClass = 'badge-neg';

        const row = `
            <tr>
                <td><small class="fw-bold text-muted">${review.user}</small></td>
                <td>⭐ ${review.score}</td>
                <td><small>${review.content}</small></td>
                <td><span class="badge ${badgeClass}">${review.sentiment}</span></td>
            </tr>
        `;
        tbody.innerHTML += row;
    });

    document.getElementById('resultSection').classList.remove('d-none');
}