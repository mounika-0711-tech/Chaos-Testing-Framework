# chaos_runner.py

from monitor import *
from chaos_tests.ai_failure import *
from chaos_tests.network_failure import *
from chaos_tests.db_failure import *
from chaos_tests.queue_overload import *
from chaos_tests.cascading_failure import *

tests = [
    ("AI Failure", simulate_ai_failure),
    ("Network Failure", simulate_network_loss),
    ("DB Crash", simulate_db_crash),
    ("Queue Overload", simulate_queue_overload),
    ("Cascading Failure", simulate_cascading_failure)
]

for name, test in tests:

    try:
        test()

        log_result(name, "PASSED")

    except Exception as e:

        log_result(
            name,
            f"FAILED: {e}"
        )

save_report()

print("Chaos Testing Complete")