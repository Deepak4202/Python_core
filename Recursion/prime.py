def factors(n,i):

    if i <= 0:
        return 0

    if n % i == 0:

        return 1 + factors(n,i-1)
    else:
        return factors(n,i-1)

n = int(input())
i =n
if factors(n,i) == 2:
    print("Is prime")
else:
    print("Not prime")