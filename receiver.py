import socket as sk
import threading as th
packet_count = {}
def handle(data,addr,my_socket):
    try:
        packet_detail=int(data.decode())
        print(f"packet {packet_detail} received")
        my_socket.sendto(data,addr)
        if addr not in packet_count:
            packet_count[addr] = 0
        if(packet_count[addr]==packet_detail):
            print("Packet received succesfully")
        else:
            print(f"packet {packet_count[addr]} is lost")
        packet_count[addr] += 1
    except:
        print(f"{addr} sent {data.decode()}")
        my_socket.sendto(data,addr)
        if data.decode()=="exit":
            return 0
my_socket = sk.socket(sk.AF_INET,sk.SOCK_DGRAM)
my_socket.settimeout(30)
my_IP=sk.gethostbyname(sk.gethostname())
my_socket.bind(("127.0.0.1",8888))
print("i am working")
while True:
    try:
        data,addr=my_socket.recvfrom(1024)
        my_thread=th.Thread(target=handle,args=(data,addr,my_socket))
        my_thread.start()
    except:
        print("connection is terminated due to timeout")
        break