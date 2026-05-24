import socket

target = input("Enter website or IP: ")

try:
    # Convert domain to IP
    target_ip = socket.gethostbyname(target)

    print(f"\nScanning {target_ip}...\n")

    # Scan ports 1-1000
    for port in range(1, 1001):

        

 
        scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Timeout
        scanner.settimeout(1)

        result = scanner.connect_ex((target_ip, port))

        if result == 0:
            print(f"Port {port} is OPEN")

        scanner.close()

    print("\nScan completed.")

except socket.gaierror:
    print("Invalid website or IP address.")

except Exception as e:
    print("Error:", e)