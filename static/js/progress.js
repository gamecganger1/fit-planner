async function loadProgress() {
  // Get the last 7 days
  const dates = Array.from({length: 7}, (_, i) => {
    const d = new Date();
    d.setDate(d.getDate() - (6 - i));
    return d.toISOString().split('T')[0];
  });

  const caloriesData = [];
  const burnedData = [];

  // Fetch data for each date
  for (const date of dates) {
    // Get calories intake
    const dietRes = await fetch('/api/get_diet?date=' + date);
    const dietData = await dietRes.ok ? await dietRes.json() : [];
    const totalCal = dietData.reduce((sum, item) => sum + (parseFloat(item.calories) || 0), 0);
    caloriesData.push(totalCal);

    // Get calories burned
    const workoutRes = await fetch('/api/get_workouts?date=' + date);
    const workoutData = await workoutRes.ok ? await workoutRes.json() : [];
    const totalBurned = workoutData.reduce((sum, item) => sum + (parseFloat(item.calories_burned) || 0), 0);
    burnedData.push(totalBurned);
  }

  // Create the chart
  const ctx = document.getElementById('progressChart').getContext('2d');
  new Chart(ctx, {
    type: 'line',
    data: {
      labels: dates.map(d => new Date(d).toLocaleDateString()),
      datasets: [
        {
          label: 'Calories Intake',
          data: caloriesData,
          borderColor: '#4338ca',
          backgroundColor: 'rgba(67, 56, 202, 0.1)',
          fill: true,
          tension: 0.4,
          borderWidth: 2
        },
        {
          label: 'Calories Burned',
          data: burnedData,
          borderColor: '#dc2626',
          backgroundColor: 'rgba(220, 38, 38, 0.1)',
          fill: true,
          tension: 0.4,
          borderWidth: 2
        }
      ]
    },
    options: {
      responsive: true,
      plugins: {
        legend: {
          display: true,
          position: 'top',
          labels: {
            usePointStyle: true,
            padding: 20,
            font: {
              size: 12
            }
          }
        },
        tooltip: {
          mode: 'index',
          intersect: false,
          backgroundColor: 'rgba(255, 255, 255, 0.9)',
          titleColor: '#1f2937',
          bodyColor: '#1f2937',
          borderColor: '#e5e7eb',
          borderWidth: 1,
          padding: 12,
          boxPadding: 6,
          usePointStyle: true,
          callbacks: {
            label: function(context) {
              return context.dataset.label + ': ' + context.parsed.y.toFixed(0) + ' kcal';
            }
          }
        }
      },
      scales: {
        y: {
          beginAtZero: true,
          grid: {
            color: 'rgba(0, 0, 0, 0.1)'
          },
          ticks: {
            callback: function(value) {
              return value + ' kcal';
            }
          }
        },
        x: {
          grid: {
            display: false
          }
        }
      },
      interaction: {
        intersect: false,
        mode: 'index'
      }
    }
  });
}