# ==========================================
# Using the two parameters
# ==========================================
def digits(n, total=0):

    if n == 0:
        return total
    # print(n%10)
    total += n % 10

    return digits(n//10, total)


print(digits(10203))

#=============================================
# Using single parameter
# ============================================

def digitssum(n):

    if n <= 0:
        return 0

    d = n%10

    return d +digitssum(n//10)

print(digitssum(10203))

# ==================================================
# even digit sum
# ==================================================
def digitsum1(n):
    if n <= 0:
        return 0

    d = n % 10
    if d % 2 == 0:
        return d + digitsum1(n // 10)

    return digitsum1(n//10)

print(digitsum1(10203))

#
#
#