# Create a Python package that contains two or more modules.
# Each module should define classes with attributes and methods.
# Then create another module outside the package, import the package modules,
# and create a subclass that inherits from at least one of the classes. Finally,
# create objects of both parent and child classes.

from TestEx1 import test1

class c(test1.a):

    def dis(self):
        print("From child clalling the parent")
        self.display()
#prarent object
obj = test1.a()

obj.display()

# child object
chobj = c()
chobj.dis()