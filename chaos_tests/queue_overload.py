# queue_overload.py

from queue import Queue

def simulate_queue_overload():

    q = Queue(maxsize=10)

    for i in range(100):

        try:
            q.put_nowait(i)

        except:
            print("Queue Overloaded")
            return True

    return False