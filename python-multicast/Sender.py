import socket
import sys


MULTICAST_ADDRESS = "230.0.0.0"
PORT = 4446
MESSAGE = "hello"

if len(sys.argv) > 1:
    PORT = int(sys.argv[1])
if len(sys.argv) > 2:
    MULTICAST_ADDRESS = sys.argv[2]

destination = (MULTICAST_ADDRESS, PORT)
data = MESSAGE.encode()

# A regular UDP socket can send to a multicast group.
with socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP) as sock:
    print(f'Sending: "{MESSAGE}" to {MULTICAST_ADDRESS}:{PORT}')
    sock.sendto(data, destination)
    print("Packet sent.")
