import socket

target = input("Enter target IP or domain: ")

print(f"\nScanning {target}...\n")

for port in range(1,1025):
    try:
        scanner = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        scanner.settimeout(3)

        result = scanner.connect_ex((target,port))

        if result == 0:
            print(f"Port {port} is OPEN")
        scanner.close()

    except socket.error as e:
        print(e)

print("\nScan Complete")
