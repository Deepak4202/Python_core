# Write a Python program that creates five threads competing
# for a shared resource, restricts access so that only two threads
# can enter the critical section at the same time using a semaphore,
# and prints a message whenever a thread enters and exits the critical section

import threading
import time

s = threading.Semaphore(2)

def work():

    with s:
        name = threading.current_thread().name

        print(f"{name} entered the critical section")

        time.sleep(2)

        print(f"{name} exited the critical section")


t1 = threading.Thread(target=work, name='t1')
t2 = threading.Thread(target=work, name='t2')
t3 = threading.Thread(target=work, name='t3')
t4 = threading.Thread(target=work, name='t4')
t5 = threading.Thread(target=work, name='t5')

t1.start()
t2.start()
t3.start()
t4.start()
t5.start()

t1.join()
t2.join()
t3.join()
t4.join()
t5.join()

print("Main thread completed")