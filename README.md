# 🚀 VOYAGER-X
### Python-Based Spacecraft Simulation & Mission Control System

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Platform](https://img.shields.io/badge/Platform-macOS%20Apple%20Silicon-lightgrey?logo=apple)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![License](https://img.shields.io/badge/License-Apache%202.0-blue)

**VOYAGER-X** is a Python-based spacecraft simulation project designed to model spacecraft subsystems, monitor telemetry, detect system faults, and provide a Mission Control interface for spacecraft operations.

The project follows a milestone-driven engineering approach, progressively integrating spacecraft functionality with command operations and real-time monitoring.

---

## 🎯 Project Objectives

- Simulate a spacecraft and its major subsystems.
- Monitor spacecraft telemetry and operational parameters.
- Implement fault detection and system monitoring.
- Integrate individual subsystems into one spacecraft simulation.
- Develop a Mission Control Dashboard for monitoring spacecraft status.
- Implement command and mission operations.
- Build a modular and extensible simulation architecture.

---

## ✨ Current Features

| Feature | Description | Status |
|---|---|---|
| Spacecraft Core | Main spacecraft simulation | ✅ |
| Telemetry System | Monitors spacecraft operational data | ✅ |
| Power Subsystem | Simulates spacecraft power status | ✅ |
| Fault Detection | Detects simulated system faults | ✅ |
| Spacecraft Integration | Integrates spacecraft components | ✅ |
| Mission Control Dashboard | Web-based monitoring interface | ✅ |
| Telemetry API | Provides telemetry through Flask | ✅ |
| Command Operations | Mission command and operations development | 🚧 |

---

## 🏗️ System Architecture

VOYAGER-X follows a modular architecture in which individual spacecraft components communicate with the central spacecraft system.

```text
                 VOYAGER-X
                     |
             Spacecraft Core
                     |
          +----------+----------+
          |          |          |
        Power     Telemetry   Fault
       System      System   Detection
          |          |          |
          +----------+----------+
                     |
              Mission Control
                     |
               Flask Server
                     |
              Telemetry API
                     |
              Web Dashboard
```

---

## 📊 Spacecraft Telemetry

The simulation currently tracks important spacecraft parameters.

Example telemetry output:

```text
VOYAGER-X initialized successfully!

Telemetry:
Name: VOYAGER-X
Status: OPERATIONAL
Power: 100.0
Temperature: 20.0
Distance from Earth: 0.0
```

Telemetry parameters will expand as additional spacecraft subsystems are implemented.

---

## 🖥️ Mission Control Dashboard

VOYAGER-X includes a web-based Mission Control Dashboard designed to provide a visual interface for spacecraft monitoring.

Current capabilities include:

- Spacecraft status monitoring.
- Telemetry retrieval through a Flask API.
- Live dashboard updates through periodic API requests.
- Visual presentation of spacecraft operational parameters.

**Backend:** Python / Flask  
**Frontend:** HTML / CSS / JavaScript

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core simulation |
| Flask | Backend API server |
| HTML5 | Dashboard structure |
| CSS3 | Dashboard styling |
| JavaScript | Dashboard functionality |
| Git | Version control |
| GitHub | Source code management |
| macOS | Development environment |

---

## 📁 Project Structure

```text
voyager-x/
│
├── src/
│   └── voyager_x/
│       ├── spacecraft.py
│       ├── power.py
│       ├── telemetry.py
│       └── fault_detection.py
│
├── dashboard/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── main.py
├── dashboard_server.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

*Note: This represents the current high-level project organization. Update the tree if the actual repository structure changes.*

---

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.12 or later
- Git
- macOS / Linux / Windows

### 1. Clone the Repository

```bash
git clone https://github.com/YadurajSiddarth/voyager-x.git
```

```bash
cd voyager-x
```

### 2. Create Virtual Environment

```bash
python3 -m venv .venv
```

### 3. Activate Environment

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run Spacecraft Simulation

```bash
python main.py
```

### 6. Start Mission Control Dashboard

```bash
python dashboard_server.py
```

Open your browser and navigate to:

```text
http://127.0.0.1:5000
```

---

## 🛰️ Development Roadmap

VOYAGER-X is being developed through progressive engineering milestones.

| Milestone | Description | Status |
|---|---|---|
| 0.1 | Project Foundation | ✅ Completed |
| 0.2 | Spacecraft Subsystems & Fault Detection | ✅ Completed |
| 0.3 | Spacecraft Integration | ✅ Completed |
| 0.4 | Mission Control Dashboard | ✅ Completed |
| 0.4.1 | Dashboard Improvements | ✅ Completed |
| 0.5 | Command & Mission Operations | 🚧 In Progress |
| 0.6 | Advanced Spacecraft Simulation | 🔜 Planned |
| 0.7 | Mission Planning & Automation | 🔜 Planned |
| 0.8 | Advanced Telemetry & Analytics | 🔜 Planned |
| 0.9 | Testing & Validation | 🔜 Planned |
| 1.0 | Initial Stable Release | 🔜 Planned |

---

## 🔭 Future Development

Potential future capabilities include:

- Advanced spacecraft physics simulation.
- Orbital mechanics and trajectory calculations.
- Communication subsystem simulation.
- Thermal management system.
- Battery and power management improvements.
- Mission planning and automated execution.
- Advanced fault diagnosis and recovery.
- Historical telemetry and analytics.
- Spacecraft communication simulation.

---

## 📌 Development Philosophy

VOYAGER-X is developed using a milestone-driven approach.

Each milestone focuses on:

1. Designing individual components.
2. Implementing functionality.
3. Integrating components into the spacecraft.
4. Testing and validating functionality.
5. Documenting development progress.

The objective is to build a structured, modular, and extensible spacecraft simulation rather than a single standalone Python script.

---

## 📜 License

This project is licensed under the **Apache License 2.0**.

See the [LICENSE](LICENSE) file for details.

---

## 👨‍🚀 Project

**VOYAGER-X — Exploring Space Through Simulation.**

GitHub: https://github.com/YadurajSiddarth/voyager-x

*Developed as an ongoing spacecraft simulation and mission operations engineering project.*