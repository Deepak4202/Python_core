# Write a Python program in which three worker threads wait
# until a synchronization signal is received, the main thread sleeps
# for two seconds and then signals all waiting threads using an event,
# after which each worker thread prints a message indicating that it has started execution


import threading
import time

event = threading.Event()

def worker():
    print(f"{threading.current_thread().name} is waiting...")

    event.wait()  # Wait until the signal is received

    print(f"{threading.current_thread().name} started execution")


t1 = threading.Thread(target=worker, name="Thread-1")
t2 = threading.Thread(target=worker, name="Thread-2")
t3 = threading.Thread(target=worker, name="Thread-3")

# Start all worker threads
t1.start()
t2.start()
t3.start()

# Main thread waits for 2 seconds
time.sleep(2)

print("Main thread sending signal...")

# Send signal to all waiting threads
event.set()

# Wait for all workers to complete
t1.join()
t2.join()
t3.join()

print("Main thread completed")