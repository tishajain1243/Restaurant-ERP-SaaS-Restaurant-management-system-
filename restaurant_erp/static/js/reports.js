// Daily Chart
const dailyCtx = document.getElementById('dailyChart').getContext('2d');
new Chart(dailyCtx, {
    type: 'bar',
    data: {
        labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
        datasets: [{
            label: 'Daily Sales',
            data: [12, 19, 3, 5, 2, 3, 7], // ✅ Backend से dynamic data inject कर सकते हो
            backgroundColor: '#007bff'
        }]
    }
});

// Weekly Chart
const weeklyCtx = document.getElementById('weeklyChart').getContext('2d');
new Chart(weeklyCtx, {
    type: 'line',
    data: {
        labels: ['Week 1', 'Week 2', 'Week 3', 'Week 4'],
        datasets: [{
            label: 'Weekly Revenue',
            data: [200, 450, 300, 600],
            borderColor: '#28a745',
            fill: false
        }]
    }
});

// Monthly Chart
const monthlyCtx = document.getElementById('monthlyChart').getContext('2d');
new Chart(monthlyCtx, {
    type: 'pie',
    data: {
        labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May'],
        datasets: [{
            label: 'Monthly Orders',
            data: [120, 90, 150, 80, 200],
            backgroundColor: ['#007bff', '#ffc107', '#28a745', '#dc3545', '#6f42c1']
        }]
    }
});