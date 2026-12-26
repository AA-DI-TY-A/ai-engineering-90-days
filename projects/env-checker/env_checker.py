#MY ENVIRONMENT CHECKER
import platform
from pathlib import Path
import argparse
import sys

print("---Checking Environment---")
name = input("Enter your name: ")
print("Hello", {name})

print("Your python version is:", platform.python_version())
print("Your OS is:", platform.system(), platform.release())

parser = argparse.ArgumentParser(description="Check a project folder.")
parser.add_argument("path", nargs="?", default=".", help="folder to check")
root = Path(parser.parse_args().path)

if not root.is_dir():
    print("Error:", root, "is not a folder")
    sys.exit(2)

folders = ["projects", "day03"]
files = ["day03/helloai.py", "README.md", ".gitignore"]

for folder in folders:
    if (root/folder).is_dir():
        print("OK     ", folder)
    else:
        print("MISSING", folder)

for file in files:
    if (root/file).is_file():
        print("OK     ", file)
    else:
        print("MISSING", file)