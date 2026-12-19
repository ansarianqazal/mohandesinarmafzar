"""
Tamrin 2: Daryaft va namayesh 100 packet az kart-e shabake
Install: pip install scapy
Run as Administrator/root if packet capture permission is required.
"""
from scapy.all import sniff, get_if_list, IP, IPv6, TCP, UDP, ICMP, packet


def protocol_name(pkt):
    if TCP in pkt:
        return "TCP"
    if UDP in pkt:
        return "UDP"
    if ICMP in pkt:
        return "ICMP"
    if IPv6 in pkt:
        return "IPv6 (other)"
    if IP in pkt:
        return f"IP (protocol={pkt[IP].proto})"
    return "Other"


def packet_info(pkt, number):
    if IP in pkt:
        source, destination = pkt[IP].src, pkt[IP].dst
    elif IPv6 in pkt:
        source, destination = pkt[IPv6].src, pkt[IPv6].dst
    else:
        source, destination = "Unknown", "Unknown"

    source_port = pkt.sport if hasattr(pkt, "sport") else "-"
    destination_port = pkt.dport if hasattr(pkt, "dport") else "-"
    print(
        f"{number:03d} | Src: {source} | Dst: {destination} | "
        f"Protocol: {protocol_name(pkt)} | SrcPort: {source_port} | "
        f"DstPort: {destination_port} | Size: {len(pkt)} byte"
    )


def main():
    interfaces = get_if_list()
    if not interfaces:
        print("Kart-e shabake-i peyda نشد.")
        return

    print("Kart-haye shabake:")
    for index, name in enumerate(interfaces, start=1):
        print(f"{index}. {name}")

    try:
        choice = int(input("Shomare kart-e shabake ra entekhab konid: "))
        if not 1 <= choice <= len(interfaces):
            print("Entekhab namotabar ast.")
            return
    except ValueError:
        print("Lotfan yek adad vared konid.")
        return

    selected = interfaces[choice - 1]
    print(f"Dar hale gereftan 100 packet az {selected} ...")
    print("Baraye gereftan packet ha momken ast chand lahze sabr konid.")

    try:
        packets = sniff(iface=selected, count=100, store=True)
        print("\nNo. | Source | Destination | Protocol | SrcPort | DstPort | Size")
        print("-" * 100)
        for number, pkt in enumerate(packets, start=1):
            packet_info(pkt, number)
    except PermissionError:
        print("Dastresi kafi nist. Terminal ra ba Administrator/root ejra konid.")
    except OSError as error:
        print(f"Khata dar capture: {error}")
    except Exception as error:
        print(f"Khata: {error}")


if __name__ == "__main__":
    main()
