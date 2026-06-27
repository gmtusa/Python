#!usr/bin/env python3

import platform
import getpass

print("===================================")
print("     OnePlus 8T Linux Dashboard")
print("===================================")
print()

print(f"User   : {getpass.getuser()}")
print(f"System : {platform.system()}")
print(f"Release: {platform.release()}")
print(f"Machine: {platform.machine()}")
print(f"Python : {platform.python_version()}")
