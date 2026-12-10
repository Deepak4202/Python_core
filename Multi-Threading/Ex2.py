# Write a Python program that creates three separate threads
# where each thread prints numbers from 1 to 5, and every printed number must be prefixed
# with the name of the thread that printed it, such as “Thread-1: 3”

from threading import Thread,current_thread
import time

def print1to5():
    for i in range(1,6):
        print(f"{current_thread().name}: {i}")
        time.sleep(3)

t1 = Thread(target= print1to5,name="Thread-1")
t2 = Thread(target=print1to5,name = "Thread-2")
t3 = Thread(target=print1to5,name = "Thread-3")

t1.start()
time.sleep(1)
t2.start()
time.sleep(1)
t3.start()
time.sleep(1)

# t1.join()
# t2.join()
# t3.join()