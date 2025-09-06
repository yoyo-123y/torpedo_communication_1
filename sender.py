import socket as sk

my_socket = sk.socket(sk.AF_INET,sk.SOCK_DGRAM)
my_socket.settimeout(30)
my_IP=sk.gethostbyname(sk.gethostname())
packet_num=0
msg_arr=[]
data_tup=("127.0.0.1",8888)
while True:
    msg=input("write your message = ")
    msg_arr.append(msg)
    try:
        packet_msg=str(packet_num)
        my_socket.sendto(packet_msg.encode(),data_tup)
        data_msg,addr_msg=my_socket.recvfrom(1024)
        if(int(data_msg)==packet_num):
            print("packet is received succesfully")
        else:
            print(f"packet {packet_num} is lost")
            my_socket.sendto(msg_arr[packet_num-1].encode(),data_tup)
            data,addr=my_socket.recvfrom(1024)
        packet_num+=1
        my_socket.sendto(msg.encode(),data_tup)
        data,addr=my_socket.recvfrom(1024)
        print(f"{addr} sent {data.decode()}")
    except:
        print("timeout error")