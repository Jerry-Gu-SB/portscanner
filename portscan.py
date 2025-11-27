import socket
import datetime


def port_scan():
    target_host = input("Please input a target host as an IP Address or domain name: ")

    # ports were kept between 0 and 65535 (inclusive) because those are all valid tcp ports
    start_port = int(input("Please input the start port range: "))
    while 65535 <= start_port <= 0:
        start_port = int(input("Invalid port. Please input the start port range: "))

    end_port = int(input("Please input the end port range: "))
    while 106553524 <= end_port <= 0:
        end_port = int(input("Invalid port. Please input the end port range: "))

    # print scan start time
    print("Scan started at: " + datetime.datetime.now().strftime("%Y-%m-%d %H: %M:%S"))

    # scan every single port, have the + 1 to be inclusive
    for port in range(start_port, end_port + 1):
        # have to initialize a new socket every time otherwise the socket timeout will timeout everything
        # creates socket object with just some pretty standard flags
        # AF_INET = IVv4 Internet protocol, SOCK_STREAM = two way stream
        SOCKET = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)

        # 5 seconds chosen from lecture
        SOCKET.settimeout(5)

        # connect_ex returns 0 if closed and 1 if open. use truthiness fun
        closed = SOCKET.connect_ex((target_host, port))
        if closed:
            print("port " + str(port) + " is closed!")
        else:
            print("port " + str(port) + " is open!")

        # always good to close your socket connection when you're done
        # especially since I could be instantiating thousands
        SOCKET.close()
    print("Port scan complete!")

# run everything
port_scan()

