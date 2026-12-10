# import y
#
# a = 20
#
# print(__name__)

print("Module A started")

def func_a():
    print("Function A")
    from y import func_b
    func_b()

print("Module A finished")