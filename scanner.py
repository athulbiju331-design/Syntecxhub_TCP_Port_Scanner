import socket
import threading
from datetime import datetime

start_time = datetime.now()

print("=" * 50)
print("         TCP PORT SCANNER")
print("         Developed by Athul")
print("=" * 50)

try:
    target = input("Enter Target IP: ")

    socket.gethostbyname(target)

except socket.gaierror:
    print("Invalid IP Address")
    exit()

start_port = int(input("Enter Start Port: "))
end_port = int(input("Enter End Port: "))

print("\n" + "-" * 50)
print(f"Scanning Target: {target}")
print(f"Scanning started at: {datetime.now()}")
print("-" * 50)

open_ports = []


def scan_port(port):

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    sock.settimeout(1)

    result = sock.connect_ex((target, port))

    if result == 0:

        try:
            service = socket.getservbyport(port)
        except:
            service = "Unknown Service"

        print(f"[+] Port {port} is OPEN --> {service}")

        open_ports.append((port, service))

    sock.close()


threads = []

for port in range(start_port, end_port + 1):

    thread = threading.Thread(target=scan_port, args=(port,))

    threads.append(thread)

    thread.start()


for thread in threads:
    thread.join()


with open("results.txt", "w") as file:

    file.write(f"Scan Results for {target}\n")
    file.write("-" * 40 + "\n")

    for port, service in open_ports:
        file.write(f"Port {port} OPEN --> {service}\n")


end_time = datetime.now()

print("\n" + "-" * 50)
print("Scan Completed")
print(f"Open ports found: {len(open_ports)}")
print(f"Scan Duration: {end_time - start_time}")
print("Results saved in results.txt")
print("-" * 50)
