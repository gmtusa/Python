import platform
import getpass
import socket

print("=" * 40)
print("System Information")
print("=" * 40)

print(f"User      : {getpass.getuser()}")
print(f"Hostname  : {socket.gethostname()}")
print(f"OS        : {platform.system()}")
print(f"Release   : {platform.release()}")
print(f"Machine   : {platform.machine()}")
print(f"Python    : {platform.python_version()}")

print("=" * 40)
