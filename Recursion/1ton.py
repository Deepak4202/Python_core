def number1ton(n):
    if  n <= 0:
        return
    number1ton(n-1)
    print(n)

n = int(input("Enter your number : "))

number1ton(n)