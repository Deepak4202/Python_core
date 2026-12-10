# Write a Python program that creates a worker thread which prints
# “Hello from worker thread” while the main thread prints “Hello from main thread”,
# and ensure that the main thread waits for the worker thread
# to finish execution before the program exits
import time
from threading import Thread, current_thread

def work():
    time.sleep(2)
    print(f"Hello from worker thread: {current_thread().name}")
    time.sleep(5)


wt1 = Thread(target=work ,name="Deepak",daemon=True)
wt2 = Thread(target=work, name="Deepak1",daemon=True)

wt1.start()
wt2.start()

print("Hello from main thread")

# wt1.join()
# wt2.join()

print("Main thread completed")