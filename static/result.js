// static/result.js

// Stars per repo
new Chart(document.getElementById('starsChart'), {
    type: 'bar',
    data: {
        labels: repoNames,
        datasets: [{
            label: 'Stars',
            data: repoStars,
            backgroundColor: 'rgba(75, 135, 221, 0.6)'
        }]
    },
    options: { responsive: true }
});

// Forks per repo
new Chart(document.getElementById('forksChart'), {
    type: 'bar',
    data: {
        labels: repoNames,
        datasets: [{
            label: 'Forks',
            data: repoForks,
            backgroundColor: 'rgba(106, 192, 140, 0.6)'
        }]
    },
    options: { responsive: true }
});

// Languages Pie Chart
new Chart(document.getElementById('languagesChart'), {
    type: 'pie',
    data: {
        labels: langLabels,
        datasets: [{
            data: langCounts,
            backgroundColor: [
                '#36a2eb','#4bc0c0','#9966ff','#ff9f40','#ff6384','#77dd77'
            ]
        }]
    },
    options: { responsive: true }
});
