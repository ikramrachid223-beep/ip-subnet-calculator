import ipaddress

def calculate_subnet(ip_input):
    network = ipaddress.ip_interface(ip_input)
    subnet = network.network

    hosts = list(subnet.hosts())

    return {
        "ip": str(network.ip),
        "network": str(subnet.network_address),
        "broadcast": str(subnet.broadcast_address),
        "netmask": str(subnet.netmask),
        "ip_type": "Private" if network.ip.is_private else "Public",
        "prefix": subnet.prefixlen,
        "total_addresses": subnet.num_addresses,
        "first_usable": str(hosts[0]) if hosts else "N/A",
        "last_usable": str(hosts[-1]) if hosts else "N/A",
        "usable_hosts": len(hosts)
    }