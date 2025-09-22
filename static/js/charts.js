// Admin Dashboard Charts Example
document.addEventListener("DOMContentLoaded", function() {
    const ordersChartElem = document.getElementById('ordersChart');
    if (ordersChartElem) {
        const ctx = ordersChartElem.getContext('2d');
        new Chart(ctx, {
            type: 'bar',
            data: {
                labels: ['Jan','Feb','Mar','Apr','May','Jun'],
                datasets: [{
                    label: 'Orders',
                    data: [12, 19, 8, 15, 10, 20],
                    backgroundColor: 'rgba(220,53,69,0.7)',
                    borderColor: 'rgba(220,53,69,1)',
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { display: false },
                    title: {
                        display: true,
                        text: 'Orders Over Last 6 Months',
                        color: '#dc3545',
                        font: { size: 18 }
                    }
                },
                scales: { y: { beginAtZero: true } }
            }
        });
    }
});
