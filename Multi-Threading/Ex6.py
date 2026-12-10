# Write a Python program where one thread prints “A started”
# and then sleeps for two seconds, another thread prints “B started”,
# and the execution order is controlled in
# such a way that the second thread starts only after the first thread has completely finished

import threading
import time

def task_a():
    print("A started")
    time.sleep(2)
    print("A completed")

def task_b():
    print("B started")

t1 = threading.Thread(target=task_a, name="Thread-A")
t2 = threading.Thread(target=task_b, name="Thread-B")

t1.start()
t1.join()   # Wait until Thread-A completely finishes

t2.start()

t2.join()

print("Main thread completed")