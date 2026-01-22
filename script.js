let intervalId = null;

// This function gets data from backend
async function updateTraffic() {
    try {
        // Ask backend for traffic data
        const response = await fetch("http://127.0.0.1:8000/traffic");

        // Convert response to JSON
        const data = await response.json();

        // Show data on dashboard
        document.getElementById("vehicleCount").innerText = data.vehicle_count;
        document.getElementById("avgSpeed").innerText = data.average_speed + " km/h";

        const congestionEl = document.getElementById("congestion");
        congestionEl.innerText = data.congestion;
        congestionEl.className = data.congestion.toLowerCase();

    } catch (error) {
        console.log("Backend not running");
    }
}

// Start automatic updates
function startMonitoring() {
    if (!intervalId) {
        updateTraffic();
        intervalId = setInterval(updateTraffic, 2000);
    }
}

// Stop updates
function stopMonitoring() {
    clearInterval(intervalId);
    intervalId = null;
}

// Start when page opens
startMonitoring();
