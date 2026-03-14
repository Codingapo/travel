document.addEventListener('DOMContentLoaded', function() {
    // Fetch and display total stats
    fetchStats();
    
    // Fetch and display charts
    fetchRevenueData();
    fetchForecastData();
    fetchSegmentData();
    fetchAnomalyData();
    fetchDalaniBookings();

    // Refresh Dalani bookings every 10 seconds
    setInterval(fetchDalaniBookings, 10000);
});

function fetchStats() {
    fetch('/api/sales')
        .then(response => response.json())
        .then(data => {
            const totalRevenue = data.reduce((sum, sale) => sum + sale.revenue, 0);
            document.getElementById('total-revenue').innerText = `$${totalRevenue.toLocaleString(undefined, {minimumFractionDigits: 2, maximumFractionDigits: 2})}`;
        });

    fetch('/api/customers')
        .then(response => response.json())
        .then(data => {
            document.getElementById('total-customers').innerText = data.length;
        });
}

function fetchRevenueData() {
    fetch('/api/sales')
        .then(response => response.json())
        .then(data => {
            // Group by date
            const grouped = data.reduce((acc, sale) => {
                const date = sale.booking_date;
                acc[date] = (acc[date] || 0) + sale.revenue;
                return acc;
            }, {});

            const labels = Object.keys(grouped).sort();
            const values = labels.map(label => grouped[label]);

            const ctx = document.getElementById('revenueChart').getContext('2d');
            new Chart(ctx, {
                type: 'line',
                data: {
                    labels: labels,
                    datasets: [{
                        label: 'Daily Revenue',
                        data: values,
                        borderColor: '#3498db',
                        backgroundColor: 'rgba(52, 152, 219, 0.1)',
                        fill: true
                    }]
                },
                options: {
                    responsive: true,
                    scales: {
                        y: { beginAtZero: true }
                    }
                }
            });
        });
}

function fetchForecastData() {
    fetch('/api/forecast')
        .then(response => response.json())
        .then(data => {
            const labels = data.map(item => item.date);
            const values = data.map(item => item.predicted_revenue);

            const ctx = document.getElementById('forecastChart').getContext('2d');
            new Chart(ctx, {
                type: 'line',
                data: {
                    labels: labels,
                    datasets: [{
                        label: 'Predicted Revenue',
                        data: values,
                        borderColor: '#e67e22',
                        borderDash: [5, 5],
                        fill: false
                    }]
                },
                options: {
                    responsive: true,
                    scales: {
                        y: { beginAtZero: true }
                    }
                }
            });
        });
}

function fetchSegmentData() {
    fetch('/api/segment')
        .then(response => response.json())
        .then(data => {
            const counts = data.reduce((acc, customer) => {
                const segment = customer.segment_name;
                acc[segment] = (acc[segment] || 0) + 1;
                return acc;
            }, {});

            const labels = Object.keys(counts);
            const values = labels.map(label => counts[label]);

            const ctx = document.getElementById('segmentChart').getContext('2d');
            new Chart(ctx, {
                type: 'pie',
                data: {
                    labels: labels,
                    datasets: [{
                        data: values,
                        backgroundColor: ['#1abc9c', '#3498db', '#9b59b6']
                    }]
                },
                options: {
                    responsive: true
                }
            });
        });
}

function fetchAnomalyData() {
    fetch('/api/anomaly')
        .then(response => response.json())
        .then(data => {
            const list = document.getElementById('anomaly-list');
            list.innerHTML = '';
            
            if (data.length === 0) {
                list.innerHTML = '<p class="alert alert-success">No significant risks detected.</p>';
            } else {
                data.forEach(anomaly => {
                    const div = document.createElement('div');
                    div.className = `alert ${anomaly.type === 'Drop' ? 'alert-danger' : 'alert-success'}`;
                    div.innerText = `${anomaly.date}: Unusual ${anomaly.type} in revenue ($${anomaly.revenue.toLocaleString()})`;
                    list.appendChild(div);
                });
            }
        });
}

function fetchDalaniBookings() {
    fetch('/api/bookings')
        .then(response => response.json())
        .then(data => {
            document.getElementById('active-bookings').innerText = data.length;
            const tbody = document.getElementById('booking-table-body');
            tbody.innerHTML = '';
            
            data.sort((a, b) => new Date(b.received_at) - new Date(a.received_at));
            
            data.forEach(booking => {
                const tr = document.createElement('tr');
                tr.innerHTML = `
                    <td style="padding: 10px; border-bottom: 1px solid #ecf0f1;">${booking.dalani_booking_id}</td>
                    <td style="padding: 10px; border-bottom: 1px solid #ecf0f1;">${booking.customer_name}</td>
                    <td style="padding: 10px; border-bottom: 1px solid #ecf0f1;">${booking.destination}</td>
                    <td style="padding: 10px; border-bottom: 1px solid #ecf0f1;">$${booking.amount.toLocaleString()}</td>
                    <td style="padding: 10px; border-bottom: 1px solid #ecf0f1;"><span style="background-color: #d4edda; color: #155724; padding: 4px 8px; border-radius: 4px; font-size: 0.8em;">${booking.status}</span></td>
                `;
                tbody.appendChild(tr);
            });
        });
}
