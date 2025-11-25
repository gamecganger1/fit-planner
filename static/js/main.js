// static/js/main.js
// This file can handle global JS such as reminders (basic local reminder via setInterval)
(function(){
  // Simple reminder demo: check localStorage for reminders
  function showNotification(msg) {
    if (Notification && Notification.permission === "granted") {
      new Notification("FitPlanner", { body: msg });
    } else {
      console.log("Reminder:", msg);
      // fallback alert (avoid annoying alerts)
      // alert(msg);
    }
  }

  // Request permission for desktop notifications (optional)
  if (window.Notification && Notification.permission !== "granted") {
    Notification.requestPermission().then(function(permission) {
      // nothing
    });
  }

  // Example: Check every 60s for missed workouts stored in localStorage (you could expand)
  setInterval(() => {
    try {
      const reminders = JSON.parse(localStorage.getItem('fit_reminders') || '[]');
      const now = new Date();
      reminders.forEach(r => {
        if (!r.sent && new Date(r.time) <= now) {
          showNotification(r.text || 'Time for your workout!');
          r.sent = true;
        }
      });
      localStorage.setItem('fit_reminders', JSON.stringify(reminders));
    } catch(e) {
      // ignore
    }
  }, 60000);
})();