# Even numbers in given range

def evenrange(s,e):
    if s >e:
        return
    if s % 2 == 0:
        print(s)
    evenrange(s+1,e)


evenrange(1,20)
