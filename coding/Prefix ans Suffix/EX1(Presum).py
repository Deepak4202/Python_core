# Create a Prefix Sum Array
# Given an integer array:
# nums = [3, 1, 4, 2, 5]
# Create a new array where every element contains the sum of all elements from index 0 to that position.
# Expected output:
# [3, 4, 8, 10, 15]

l= [3,1,4,2,5]


sume =0
for i in range(len(l)):
    sume+=l[i]
    l[i] = sume
    # print(l[i])

print(l)