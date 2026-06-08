# monitor.py

import json
from datetime import datetime

results = []

def log_result(test_name, status):

    results.append({
        "test": test_name,
        "status": status,
        "timestamp": str(datetime.now())
    })

def save_report():

    with open(
        "reports/test_results.json",
        "w"
    ) as f:

        json.dump(
            results,
            f,
            indent=4
        )