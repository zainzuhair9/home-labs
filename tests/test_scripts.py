import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__),"..","scripts"))
from subnet_calculator import info
from log_analyzer import analyze
from phishing_header_check import check
def test_subnet():
    r=info("192.168.10.0/24"); assert r["usable"]==254 and r["first"]=="192.168.10.1"
def test_bruteforce():
    p=os.path.join(os.path.dirname(__file__),"..","03-siem-soc","sample-logs","security.log")
    a=analyze(p); assert any("BRUTE FORCE" in x for x in a) and any("CRITICAL" in x for x in a)
def test_phishing():
    assert check("Authentication-Results: spf=fail dkim=pass dmarc=pass")
