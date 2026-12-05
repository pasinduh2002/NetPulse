import socket

domain = "google.com"

try:
    ip = socket.gethostbyname(domain)

    print("Domain:", domain)
    print("IP Address:", ip)

except Exception:
    print("DNS Lookup Failed")
