# Modify the previous program so that the shared variable counter is
# updated in a thread-safe manner using threading.Lock,
# and ensure that the final printed value of the counter is always correct.

import threading
import time

counter = 0
lock = threading.Lock()
def add():
    global counter

    for i in range(100000):

        # Allows another thread to run
        # race condition was occur that why it shows 100000 or less then or equal to 200000
        with lock:
            temp = counter
            time.sleep(0.1)
            counter = temp + 1



t1 = threading.Thread(target=add)
t2 = threading.Thread(target=add)

t1.start()
t2.start()
t1.join()
t2.join()
print(counter)


