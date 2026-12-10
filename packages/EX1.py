# Write a Python program that attempts to dynamically
# import a module at runtime.
# The program should only import the module if it actually exists;
# otherwise, it should print "Module does not exist".
from importlib import import_module
try:
    a = import_module(input("Enter Your module name: "))
except ModuleNotFoundError :
    print("Module does not exist")
else:
    print("Module imported successfully ")
