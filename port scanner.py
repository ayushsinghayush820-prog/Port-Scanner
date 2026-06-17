import socket

target = "127.0.0.1"
port = [21,22,23,80,443,3306,8080]

print(f"scanning {target}....")

for port in port:
  sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
  sock.settimeout(1)
  result = sock.connect_ex((target, port))

  if result == 0:
    print(f"port {port} is OPEN")
  else :
    print(f"port {port} is CLOSED")

  sock.close()

print("Scan complete!")

