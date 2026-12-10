# sum of even numbers in a given range
# using global variable and
# total = 0
# def evensum(s,e):
#     global total
#
#     if s>e:
#         return
#     if s % 2 == 0:
#         total += s
#     evensum(s+1,e)
#     # print(total)
#
#     return total
#
# print(evensum(1,10))
# ==============================================
# with out using any variable for sume count
import sys
from threading import Thread
sys.setrecursionlimit(100000000)
def evensum(s,e):

    if s>e:
        return 0

    if s % 2 == 0:

        return s + evensum(s+1,e)
    else:
        return evensum(s+1,e)


print(evensum(0,1100))


def evs(s,e):
    sume = 0

    for i in range(s,e+1):
        if i%2 == 0:
            sume +=1
    return sume


# t1 = Thread(target=evensum,args=(5,10))
#
# t2 = Thread(target=evs,args=(5,10))
#
# t1.start()
# t2.start()
#
# print(t1)
# print(t2)
