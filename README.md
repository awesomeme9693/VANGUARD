# VANGUARD-Core: Modular Cyber Defense Framework

**VANGUARD-Core** is an industry-inspired, AI-ready cyber defense platform designed to simulate critical security modules. This project demonstrates clean, efficient code for security agent development, data pipelines, and threat hunting automation.

## 🛡️ Core Modules
* **EDR Module (Endpoint Detection & Response)**: Implements real-time file integrity monitoring using SHA-256 fingerprinting and behavioral anomaly detection.
* **SIEM Module (Security Information & Event Management)**: A robust data pipeline that ingests endpoint logs into a centralized dashboard for threat visualization.
* **UEBA Logic (User and Entity Behavior Analytics)**: Heuristic-based monitoring of system resource spikes to identify suspicious process activities.

## 🚀 Key Responsibilities Demonstrated
* **Detection Algorithms**: Engineered algorithms to detect file tampering and resource-intensive anomalies.
* **Log Parsing & Dashboards**: Developed automated workflows to transform structured JSON logs into actionable security insights.
* **Solution Hardening**: Optimized for low-latency system auditing and modular integration.

## 🧪 Test Report (Verified)
- **File Integrity**: SUCCESS. Detected unauthorized modifications in monitored directories.
- **Data Pipeline**: SUCCESS. Seamless integration between the EDR Agent and SIEM Dashboard via structured JSON logging.
- **UI/UX**: SUCCESS. Generated incident frequency charts using Pandas and Matplotlib.

## 🛠️ Setup & Deployment
1. Install dependencies: `pip install -r requirements.txt`
2. Run Security Agent: `python agent/vanguard_engine.py`
3. Run SIEM Dashboard: `python analytics/vanguard_siem.py`
