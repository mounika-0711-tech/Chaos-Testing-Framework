📄 Chaos Testing Framework
🚀 Overview

The Chaos Testing Framework is a Python-based system designed to simulate real-world system failures and evaluate the resilience, stability, and behavior of backend systems under stress.

It intentionally injects failures into different components like AI services, databases, networks, and queues, then logs system behavior and generates structured reports.

🎯 Objective
Simulate real-world system failures
Test system resilience under stress conditions
Analyze cascading failure behavior
Generate structured test reports (JSON)
Improve backend fault tolerance understanding
🧱 System Architecture
+----------------------+
| Chaos Controller     |
+----------+-----------+
           |
           v
+----------------------+
| Failure Injectors    |
+----------------------+
| AI Failure           |
| Network Failure      |
| DB Crash            |
| Queue Overload      |
| Cascading Failure    |
+----------+-----------+
           |
           v
+----------------------+
| Target System        |
+----------------------+
           |
           v
+----------------------+
| Monitoring & Logs    |
+----------------------+
📁 Project Structure
chaos-testing-framework/
│
├── chaos_tests/
│   ├── ai_failure.py
│   ├── network_failure.py
│   ├── db_failure.py
│   ├── queue_overload.py
│   └── cascading_failure.py
│
├── reports/
│   └── test_results.json
│
├── monitor.py
├── chaos_runner.py
└── requirements.txt
⚙️ Features
🤖 AI service failure simulation
🌐 Network outage simulation
🗄️ Database crash simulation
📦 Queue overload simulation
🔗 Cascading failure propagation
📊 Centralized test runner
📝 JSON report generation
📡 Real-time monitoring logs
🛠️ Technologies Used
Python 3
SQLite3
Requests Library
Queue Module
JSON
OS & System Modules
Random Module
📦 Installation
1. Clone the repository
git clone https://github.com/mounika-0711-tech/Chaos-Testing-Framework.git
cd Chaos-Testing-Framework
2. Install dependencies
pip install -r requirements.txt
▶️ How to Run

Run the chaos testing framework:

python chaos_runner.py
📊 Sample Output
Injecting AI Failure...
Network Failure Detected
Database Crash Simulated
Queue Overloaded
AI Failed
Recommendation Service Failed
Notification Service Failed
Payment Service Delayed

Chaos Testing Complete
📄 Generated Report

After execution, results are saved in:

reports/test_results.json
Example:
[
  {
    "test": "AI Failure",
    "status": "FAILED: AI Model Service Unavailable",
    "timestamp": "2026-06-08 12:30:00"
  },
  {
    "test": "Network Failure",
    "status": "PASSED",
    "timestamp": "2026-06-08 12:30:01"
  }
]
