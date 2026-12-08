import socket
import sys


MULTICAST_ADDRESS = "230.0.0.0"
PORT = 4446
BUFFER_SIZE = 2048

if len(sys.argv) > 1:
    PORT = int(sys.argv[1])
if len(sys.argv) > 2:
    MULTICAST_ADDRESS = sys.argv[2]

print(f"Listening on {MULTICAST_ADDRESS}:{PORT}")

# Bind to all local interfaces, then join the multicast group.
with socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP) as sock:
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind(("", PORT))

    membership = socket.inet_aton(MULTICAST_ADDRESS) + socket.inet_aton("0.0.0.0")
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, membership)

    print("Waiting for multicast messages...")
    try:
        while True:
            data, address = sock.recvfrom(BUFFER_SIZE)
            print(f"Received from {address[0]}: {data.decode(errors='replace')}")
    except KeyboardInterrupt:
        print("\nReceiver stopped.")
