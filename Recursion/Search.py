# ==============================
# linear search
# =============================

# l = list(map(int,input().split()))
l = [10,2,4,13,52,55,2,43,5]
target = 5

def linearsearch(l,target,idex =0):

    if l[idex] == target:
        return True

    return linearsearch(l,target,idex+1)


print(linearsearch(l,target))


def binarysearch(l,target,s,e):

    mid = (s+e)//2

    if l[mid] == target:
        return True

    if l[mid] > target:
        e = mid-1
        return binarysearch(l,target,s,e)

    else:
        s = mid+1
        return binarysearch(l,target,s,e)

print(binarysearch([1,2,3,4,5,6,7,8,9],8,0,len([1,2,3,4,5,6,7,8,9])))




