#MY ENVIRONMENT CHECKER
import platform
from pathlib import Path

print("---Checking Environment---")
name = input("Enter your name: ")
print("Hello", {name})

print("Your python version is:", platform.python_version())
print("Your OS is:", platform.system(), platform.release())

if Path("projects").is_dir():
    print("OK      projects/")
else:
    print("MISSING projects/")

if Path("day03/hello_ai.py").is_file():
    print("OK      day03/helloai.py")
else:
    print("MISSING day03/helloai.py")