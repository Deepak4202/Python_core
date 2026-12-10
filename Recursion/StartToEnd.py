def ran(s,e):

    if s>e:
        return
    print(s)
    ran(s+1,e)

s = int(input())
e = int(input())

ran(s,e)