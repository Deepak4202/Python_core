# Write a Python program where two threads increment a shared variable
# named counter exactly 100000 times each
# without using any synchronization mechanism, and print the
# final value of the counter to demonstrate inconsistent or
# incorrect results caused by a race condition
import threading
import time

counter = 0
def add():
    global counter

    for i in range(10):
        temp = counter
        time.sleep(0.1)
        # Allows another thread to run
        # race condition was occur that why it shows 100000 or less then or equal to 200000
        counter = temp + 1
        # counter+=1



t1 = threading.Thread(target=add)
t2 = threading.Thread(target=add)

t1.start()
t2.start()
t1.join()
t2.join()
print(counter)