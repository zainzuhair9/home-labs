#!/usr/bin/env python3
"""SIEM mini-analyzer - Lab 03. Detects brute force (Event 4625) in Windows-style logs.
Usage: python3 log_analyzer.py sample-logs/security.log"""
import re, sys
from collections import Counter, defaultdict
def analyze(path):
    fails=Counter(); success_after=defaultdict(int); new_admin=[]; lines=open(path).read().splitlines()
    for line in lines:
        m=re.search(r"EventID=(\d+).*?Account=(\S+).*?IP=(\S+)",line)
        if not m: continue
        eid,acct,ip=m.groups()
        if eid=="4625": fails[(acct,ip)]+=1
        if eid=="4624" and fails[(acct,ip)]>=5: success_after[(acct,ip)]+=1
        if eid in ("4720","4732"): new_admin.append(line)
    alerts=[]
    for (acct,ip),c in fails.items():
        if c>=5: alerts.append(f"BRUTE FORCE: {c} failed logins for {acct} from {ip}")
    for (acct,ip),c in success_after.items():
        alerts.append(f"CRITICAL: successful login for {acct} from {ip} after brute force")
    for a in new_admin: alerts.append(f"NEW ADMIN EVENT: {a}")
    return alerts
if __name__=="__main__":
    path=sys.argv[1] if len(sys.argv)>1 else "03-siem-soc/sample-logs/security.log"
    alerts=analyze(path)
    print("\n".join(alerts) if alerts else "No alerts")
