# Zain's Home Lab Plan — SOC / IT Support Practice

Goal: hands-on proof for SOC L1 and IT support interviews. Build in small steps, screenshot everything for LinkedIn/portfolio.

## Phase 1 — Virtual lab on your laptop (free)
Software: VirtualBox or VMware Workstation Player (free).
VMs (run 2 at a time if RAM is tight):
1. Windows Server (evaluation) — Active Directory, DNS, DHCP, Group Policy, user accounts
2. Windows 10/11 client — join to domain, test policies, password resets
3. Kali Linux — scanning your own lab only (nmap, Wireshark)
4. Ubuntu Server — Linux basics, SSH, logs

Exercises:
- Create AD users/groups, reset passwords, lock/unlock accounts
- Apply Group Policy (password policy, drive mapping, desktop restrictions)
- Break DNS/DHCP, troubleshoot, document the fix
- Capture traffic in Wireshark: DNS, HTTP, DHCP

## Phase 2 — SIEM / SOC lab (free)
- Splunk Free or Wazuh (open source) on Ubuntu VM
- Forward Windows Event Logs from Server + client
- Generate events: failed logins, new user created, service stopped
- Build 3 dashboards/alerts: brute-force attempts, new admin user, after-hours login
- Write a 1-page incident report for each alert (what, when, evidence, action)

## Phase 3 — Network lab (free, no hardware)
- Cisco Packet Tracer: small office network — router, switch, VLANs, DHCP, ACLs
- Practice subnetting until automatic

## Phase 4 — Portfolio
For each exercise: screenshot + 3 lines (goal, what I did, what I learned).
Post one per week on LinkedIn. Add "Home Lab" section to CV once Phase 1+2 done.

## Rules
- Only scan/attack machines you own in your lab. Never other people's networks.
- Keep VMs on host-only/internal network for attack practice.
- Ugly first version counts. 30 minutes a day beats waiting for a perfect setup.
