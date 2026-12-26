#MY ENVIRONMENT CHECKER
import platform
from pathlib import Path

print("---Checking Environment---")
name = input("Enter your name: ")
print("Hello", {name})

print("Your python version is:", platform.python_version())
print("Your OS is:", platform.system(), platform.release())

folders = ["projects", "day03"]
files = ["day03/helloai.py", "README.md", ".gitignore"]

for folder in folders:
    if Path(folder).is_dir():
        print("OK     ", folder)
    else:
        print("MISSING", folder)

for file in files:
    if Path(file).is_file():
        print("OK     ", file)
    else:
        print("MISSING", file)