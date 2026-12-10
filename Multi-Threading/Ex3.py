# Write a Python program in which a thread accepts two integer arguments,
# computes their sum, prints the result from inside the thread,
# and ensures that the main thread waits until the worker thread completes execution.

import threading
def sum(a,b):

    print(f"sum of {a} + {b} = {a+b}")

t1 = threading.Thread(target=sum,args=(1,2))

t1.start()
t1.join()

print("Main thread completed")