# cascading_failure.py

from chaos_tests.ai_failure import simulate_ai_failure

def simulate_cascading_failure():

    try:
        simulate_ai_failure()

    except Exception:

        print("AI Failed")

        print("Recommendation Service Failed")

        print("Notification Service Failed")

        print("Payment Service Delayed")

        return True

    return False