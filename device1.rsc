/ip address
add address=192.168.1.10/24 interface=ether1

/ip firewall filter
add chain=input action=accept protocol=tcp dst-port=22
add chain=input action=accept protocol=tcp dst-port=8291
