import socket
import time

def check_port(host, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(2)
        try:
            s.connect((host, port))
            return True
        except:
            return False

ports = [3000, 8000]
print("Checking ports...")
for i in range(10): # Try for 20 seconds
    all_open = True
    for port in ports:
        if check_port("localhost", port):
            print(f"Port {port} is OPEN.")
        else:
            print(f"Port {port} is CLOSED.")
            all_open = False
    
    with open("ports_status.txt", "w") as f:
        if all_open:
            f.write("OPEN")
            print("All servers are RUNNING.")
            break
        else:
            f.write("WAITING")
            print("Waiting...")
            time.sleep(2)
else:
    with open("ports_status.txt", "w") as f:
        f.write("CLOSED")
    print("Timed out. Servers failed to start.")
