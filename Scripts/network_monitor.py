import os

ip = "8.8.8.8"

response = os.system(f"ping {ip}")

if response == 0:
    print("Network is UP")
else:
    print("Network is DOWN")
