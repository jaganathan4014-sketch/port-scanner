import socket

def scan_ports(target, start_port, end_port):
    print(f"\nScanning target: {target}\n")

    for port in range(start_port, end_port + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(0.5)

        result = s.connect_ex((target, port))

        if result == 0:
            print(f"[OPEN] Port {port}")

        s.close()


target = input("Enter target IP (e.g. 127.0.0.1): ")
start_port = int(input("Start port: "))
end_port = int(input("End port: "))

scan_ports(target, start_port, end_port)
