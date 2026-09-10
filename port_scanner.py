import socket

print("=== Network Port Scanner ===")

target = input("Enter target IP address: ")
start_port = int(input("Enter starting port: "))
end_port = int(input("Enter ending port: "))

print(f"\nScanning {target}...")
print("-" * 40)

for port in range(start_port, end_port + 1):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)

    result = sock.connect_ex((target, port))

    if result == 0:
        try:
            service = socket.getservbyport(port)
        except:
            service = "Unknown"

        print(f"Port {port}: OPEN ({service})")
    else:
        print(f"Port {port}: CLOSED")

    sock.close()

print("\nScan completed.")
