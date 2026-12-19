import platform
import socket

print("Hello, World from Docker!")
print("Python version:", platform.python_version())
print("Operating system:", platform.system())
print("Hostname:", socket.gethostname())
