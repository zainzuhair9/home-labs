#!/usr/bin/env python3
"""Subnet calculator - Lab 02 Networking. Usage: python3 subnet_calculator.py 192.168.10.0/24"""
import ipaddress, sys
def info(cidr):
    n=ipaddress.ip_network(cidr, strict=False)
    hosts=list(n.hosts())
    return {"network":str(n.network_address),"broadcast":str(n.broadcast_address),"netmask":str(n.netmask),
            "prefix":n.prefixlen,"total":n.num_addresses,"usable":len(hosts),
            "first":str(hosts[0]) if hosts else None,"last":str(hosts[-1]) if hosts else None}
if __name__=="__main__":
    for k,v in info(sys.argv[1] if len(sys.argv)>1 else "192.168.10.0/24").items(): print(f"{k}: {v}")
