#!/usr/bin/env python3
"""Phishing header checker - Lab 06. Usage: python3 phishing_header_check.py headers.txt"""
import re,sys
def check(text):
    issues=[]
    for proto in ("spf","dkim","dmarc"):
        m=re.search(rf"{proto}=(\w+)",text,re.I)
        if not m: issues.append(f"{proto.upper()}: missing")
        elif m.group(1).lower()!="pass": issues.append(f"{proto.upper()}: {m.group(1)} (not pass)")
    frm=re.search(r"^From:.*@([\w.-]+)",text,re.M|re.I); rp=re.search(r"^Return-Path:.*@([\w.-]+)",text,re.M|re.I)
    if frm and rp and frm.group(1).lower()!=rp.group(1).lower(): issues.append(f"Domain mismatch: From {frm.group(1)} vs Return-Path {rp.group(1)}")
    return issues or ["No header red flags found"]
if __name__=="__main__":
    print("\n".join(check(open(sys.argv[1]).read() if len(sys.argv)>1 else sys.stdin.read())))
