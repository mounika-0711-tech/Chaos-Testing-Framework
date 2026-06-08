# ai_failure.py

import random

def simulate_ai_failure():
    print("Injecting AI Failure...")

    if random.random() < 0.7:
        raise Exception("AI Model Service Unavailable")

    return "AI Response Generated"