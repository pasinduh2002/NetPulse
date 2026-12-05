import socket


host = "google.com"
port = 443


connection = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

connection.settimeout(3)


result = connection.connect_ex(
    (host, port)
)


if result == 0:
    print("Port is OPEN")
else:
    print("Port is CLOSED")


connection.close()
