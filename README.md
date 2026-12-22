# Zain's Home Labs 🖥️

Hands-on IT support & cybersecurity practice labs by **Zain Hussain Zuhair Mohammed** (UAE).
IT Support & Infrastructure | Active Directory & Windows Server | Network Troubleshooting | Cybersecurity & SOC Aspirant

📧 zainzuhair9@gmail.com · 🔗 [LinkedIn](https://www.linkedin.com/in/zainzuhair9) · 🎓 Postgraduate Diploma in Cybersecurity

## Labs

| # | Lab | Skills | Status |
|---|-----|--------|--------|
| 01 | [Active Directory](01-active-directory/) | Windows Server, AD DS, DNS, DHCP, Group Policy | 🚧 In progress |
| 02 | [Networking](02-networking/) | Packet Tracer, VLANs, subnetting, ACLs, Wireshark | ⏳ Planned |
| 03 | [SIEM / SOC](03-siem-soc/) | Splunk / Wazuh, log analysis, alerts, incident reports | ⏳ Planned |
| 04 | [Linux](04-linux/) | Ubuntu Server, SSH, permissions, log review | ⏳ Planned |
| 05 | [TryHackMe Notes](05-tryhackme-notes/) | Pre Security ✅ · Cyber Security 101 🚧 | 🚧 In progress |
| 06 | [Cybersecurity](06-cybersecurity/) | Phishing, passwords, vuln scanning, IR, hardening | 🚧 In progress |
| 07 | [OT / ICS](07-ot-ics/) | OpenPLC, Modbus, Wireshark, honeypot | ⏳ Planned |

## How I document each lab
Goal → Setup → Steps → Screenshots → What broke & how I fixed it → What I learned.

## Rules
All testing is done only on virtual machines I own, on an isolated lab network.

## ▶️ Operational — run it
This repo is runnable, not just notes. No installs needed (Python 3 standard library).

```bash
make demo   # subnet calculator + SIEM brute-force detector on sample logs
make test   # run the test suite
python3 scripts/subnet_calculator.py 192.168.10.0/24
python3 scripts/log_analyzer.py 03-siem-soc/sample-logs/security.log
python3 scripts/phishing_header_check.py headers.txt
bash scripts/linux_hardening_check.sh
# Windows lab DC only: scripts/ad_lab_setup.ps1
```
CI runs tests + demos on every push (`.github/workflows/ci.yml`).
