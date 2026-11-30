const API_URL = "/api/telemetry";
const REFRESH_INTERVAL = 2000;

const $ = (id) => document.getElementById(id);

function setConnection(connected) {
  const dot = $("connectionDot");
  const text = $("connectionText");

  dot.classList.toggle("online", connected);
  dot.classList.toggle("offline", !connected);

  text.textContent = connected ? "CONNECTED" : "DISCONNECTED";
}

function formatUptime(seconds) {
  seconds = Math.floor(seconds);

  const days = Math.floor(seconds / 86400);
  const hours = Math.floor((seconds % 86400) / 3600);
  const minutes = Math.floor((seconds % 3600) / 60);
  const secs = seconds % 60;

  return `${days}d ${hours}h ${minutes}m ${secs}s`;
}

function classifyDiagnostic(message) {
  if (message.includes("CRITICAL")) return "critical";
  if (message.includes("WARNING")) return "warning";
  return "normal";
}

function updateSubsystem(id, message) {
  const element = $(id);
  const type = classifyDiagnostic(message);

  element.textContent =
    type === "critical" ? "CRITICAL" :
    type === "warning" ? "WARNING" : "NORMAL";

  element.className = `state ${type}`;
}

function renderDiagnostics(messages) {
  const container = $("diagnostics");
  container.innerHTML = "";

  let issueCount = 0;

  messages.forEach((message) => {
    const type = classifyDiagnostic(message);
    if (type !== "normal") issueCount++;

    const item = document.createElement("p");
    item.className = `diagnostic ${type}`;
    item.textContent = message;

    container.appendChild(item);
  });

  $("diagnosticCount").textContent = `${issueCount} ISSUES`;
}

function updateDashboard(data) {
  setConnection(true);

  $("missionStatus").textContent = data.status;
  $("powerValue").textContent = Number(data.power).toFixed(1);
  $("temperatureValue").textContent = Number(data.temperature).toFixed(1);
  $("distanceValue").textContent = Number(data.distance_from_earth).toFixed(3);
  $("uptimeValue").textContent = formatUptime(data.uptime_seconds);

  $("powerBar").style.width = `${data.power}%`;

  const temperaturePercent = Math.max(
    0,
    Math.min(100, ((data.temperature + 30) / 130) * 100)
  );
  $("temperatureBar").style.width = `${temperaturePercent}%`;

  $("powerStatus").textContent = data.power_status;
  updateSubsystem("powerSubStatus", data.diagnostics[0]);
  updateSubsystem("thermalSubStatus", data.diagnostics[1]);

  const hasFault = data.diagnostics.some(
    (message) => classifyDiagnostic(message) !== "normal"
  );

  $("faultSubStatus").textContent = hasFault ? "ATTENTION" : "NORMAL";
  $("faultSubStatus").className = `state ${hasFault ? "warning" : "normal"}`;

  $("coreSubStatus").textContent = data.status;
  $("coreSubStatus").className = "state normal";

  renderDiagnostics(data.diagnostics);

  $("lastUpdated").textContent = data.timestamp;
}

async function fetchTelemetry() {
  try {
    const response = await fetch(API_URL, { cache: "no-store" });

    if (!response.ok) {
      throw new Error(`HTTP error ${response.status}`);
    }

    const data = await response.json();
    updateDashboard(data);
  } catch (error) {
    setConnection(false);
    console.error("Telemetry connection failed:", error);
  }
}

// Initial connection
fetchTelemetry();

// Keep the dashboard updated
setInterval(fetchTelemetry, REFRESH_INTERVAL);