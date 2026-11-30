from flask import Flask, jsonify, send_from_directory
from threading import Thread, Lock
import time
import math

from voyager_x.spacecraft import Spacecraft
from voyager_x.power import PowerSubsystem
from voyager_x.fault_detection import FaultDetection

app = Flask(__name__, static_folder="dashboard", static_url_path="")

# Spacecraft components
spacecraft = Spacecraft("VOYAGER-X")
power_system = PowerSubsystem()
fault_detector = FaultDetection()

spacecraft.initialize()

lock = Lock()
start_time = time.time()


def simulation_loop():
    """Update simulated telemetry continuously."""
    while True:
        with lock:
            # Simulated power consumption
            power_system.consume_power(0.01)

            # Simulated temperature variation
            elapsed = time.time() - start_time
            spacecraft.temperature = 20.0 + math.sin(elapsed / 10.0) * 2.0

            spacecraft.power = power_system.battery_level

        time.sleep(2)


@app.route("/")
def dashboard():
    return send_from_directory("dashboard", "index.html")


@app.route("/api/health")
def health():
    return jsonify({"connected": True, "system": "VOYAGER-X"})


@app.route("/api/telemetry")
def telemetry():
    with lock:
        power_data = power_system.get_status()
        diagnostics = fault_detector.run_diagnostics(
            power_system.battery_level,
            spacecraft.temperature
        )

        data = {
            **spacecraft.get_telemetry(),
            **power_data,
            "diagnostics": diagnostics,
            "uptime_seconds": round(time.time() - start_time, 1),
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        }

    return jsonify(data)


if __name__ == "__main__":
    simulator = Thread(target=simulation_loop, daemon=True)
    simulator.start()

    print("\n🚀 VOYAGER-X Live Mission Control")
    print("🌐 Dashboard: http://127.0.0.1:5000")
    print("📡 API:       http://127.0.0.1:5000/api/telemetry\n")

    app.run(host="127.0.0.1", port=5000, debug=False)