#MY ENVIRONMENT CHECKER
import platform

print("---Checking Environment---")
name = input("Enter your name: ")
print("Hello", {name})

print("Your python version is:", platform.python_version())
print("Your OS is:", platform.system(), platform.release())

