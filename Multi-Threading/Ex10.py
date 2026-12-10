# Write a Python program using ThreadPoolExecutor
# with three worker threads that submits tasks to compute the square of numbers
# from 1 to 5 and prints each result as soon as the corresponding task completes


from concurrent.futures import ThreadPoolExecutor, as_completed

def square(n):
    return n * n

with ThreadPoolExecutor(max_workers=3) as executor:

    futures = []

    for i in range(1, 6):
        f = executor.submit(square, i)
        futures.append(f)

    for future in as_completed(futures):
        print("Square:", future.result())

    # for i in futures:
    #     print(i.result())

print("Main thread completed")