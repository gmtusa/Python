import platform
import getpass
import socket

def print_header():
    print("=" * 40)
    print("System Information")
    print("=" * 40)

def print_system_info():
    print(f"User      : {getpass.getuser()}")
    print(f"Hostname  : {socket.gethostname()}")
    print(f"OS        : {plstform.system()}")
    print(f"Release   : {platform.release()}")
    print(f"Machine   : {platform.machine()}")
    print(f"Python    : {platform.python_version()}")

def main():
    print_header()
    print_system_info()
    print("=" * 40)

if --name__== "__main__":
    main()
    
    

    
    
