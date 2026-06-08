# network_failure.py

import requests

def simulate_network_loss():

    try:
        requests.get(
            "https://invalid-host-name.com",
            timeout=2
        )
    except Exception as e:
        print("Network Failure Detected")
        return str(e)