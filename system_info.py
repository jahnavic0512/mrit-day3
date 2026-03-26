import os
import socket
import platform
from datetime import datetime

print("---- SYSTEM INFO ----")

# Date & Time
print("Date & Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

# Hostname
print("Hostname:", socket.gethostname())

# Python Version
print("Python Version:", platform.python_version())

# Current User
print("Current User:", os.getlogin())

# List files
files = os.listdir('.')
print("Files in Directory:")
for f in files:
    print("-", f)

# Count files
print("Total Files:", len(files))

# User Input
name = input("Enter your name: ")
print("Hello,", name)
