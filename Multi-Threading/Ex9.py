# Write a Python program that starts a
# daemon thread running an infinite loop which repeatedly prints “Running in background”,
# while the main thread sleeps for two seconds and then exits,
# and observe what happens to the daemon thread when the main program terminates


import threading
import time

def Iloop():
    while True:
        print("Running in background")


t1 = threading.Thread(target=Iloop,daemon=True)
t1.start()
time.sleep(2)

print("main Thread completed")