
# Allows one to transmit data by issueing an ping command (ICMP)
## Example
### Sender
´´´
sudo ping -c1 -p 41542b2448454c4c4f 138.91.62.132
PATTERN: 0x41542b2448454c4c4f
PING 138.91.62.132 (138.91.62.132) 56(84) bytes of data.
64 bytes from 138.91.62.132: icmp_seq=1 ttl=49 time=19.7 ms

--- 138.91.62.132 ping statistics ---
1 packets transmitted, 1 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 19.673/19.673/19.673/0.000 ms
´´´

### Server / Receiver
lau@LinuxVM:~/Listeners$ sudo python3 icmp_handler.py
[+] Command received: HELLO


# Forge custom ICMP Echo Replies
## Turn OFF replies
sudo sysctl -w net.ipv4.icmp_echo_ignore_all=1

## Turn ON replies
sudo sysctl -w net.ipv4.icmp_echo_ignore_all=0





