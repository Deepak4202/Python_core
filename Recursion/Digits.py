def digits(n):

    if n == 0:
        return
    digits(n//10)
    print(n % 10)
digits(10203)