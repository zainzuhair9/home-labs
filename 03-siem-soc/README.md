# Lab 03 — SIEM / SOC Home Lab

**Goal:** Collect Windows logs in a SIEM, detect attacks, write incident reports.

## Setup
- Ubuntu VM with Splunk Free or Wazuh
- Windows Server + client forwarding Event Logs
- Kali VM (attacker, lab network only)

## Tasks to complete & screenshot
1. Install SIEM and confirm logs are arriving
2. Generate failed logins; find them in the SIEM (Event ID 4625)
3. Create alert: 5+ failed logins in 5 minutes (brute force)
4. Create a new admin user; alert on Event ID 4720 / 4732
5. Build a small dashboard: logins, failures, new users
6. Write a 1-page incident report: what, when, evidence, action taken

## Interview answers this lab gives me
- "What is a SIEM and why do SOCs use one?"
- "How would you detect a brute-force attack?"
- "Which Windows Event IDs matter for security?"

## Screenshots
_(add here as each task is done)_

## What I learned
_(fill in after completing)_
