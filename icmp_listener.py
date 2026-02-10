from scapy.all import sniff, ICMP, Raw

MAGIC = b"AT+$"

def handle_packet(pkt):
    if ICMP in pkt and Raw in pkt and pkt[ICMP].type == 8:
        data = pkt[Raw].load

        idx = data.find(MAGIC)
        if idx != -1:
            custom = data[idx + len(MAGIC):]

            # Cut at the next MAGIC if it exists
            next_idx = custom.find(MAGIC)
            if next_idx != -1:
                custom = custom[:next_idx]

            decoded = custom.decode(errors="ignore").strip()
            print(f"[+] Command received: {decoded}")

sniff(filter="icmp", prn=handle_packet, store=False)
