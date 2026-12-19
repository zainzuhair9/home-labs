# Lab 07 — OT / ICS Cybersecurity 🏭

Industrial cybersecurity practice by Zain Hussain Zuhair Mohammed (UAE).
Backed by OPSWAT ICIP (Introduction to Critical Infrastructure Protection) + OCFA.

## Why OT security
Factories, power, water and oil & gas run on OT (Operational Technology): PLCs, HMIs, SCADA.
IT security protects data; OT security protects physical processes and safety. UAE demand: energy, utilities, manufacturing.

## Free tools for this lab
1. **OpenPLC** — virtual programmable logic controller; learn control logic safely
2. **FUXA** — web-based HMI to visualise/control simulated processes
3. **Wireshark** — capture and analyse industrial protocol traffic (e.g. Modbus TCP)
4. **Nmap** — discover/inventory lab devices (authorised lab only)
5. **MOTH (Modbus Honeypot)** — observe attacker behaviour against a fake PLC
6. **Atomic ICS** — OT attack scenarios and defences
7. **Industrial Conveyor Simulator** — see how an incident affects a process
8. **TAPROOT** — map networks from PCAP files
9. **OT Threat Feeds** — track real OT incidents

## Tasks to complete & screenshot
1. Run OpenPLC, create simple ladder logic (start/stop motor)
2. Connect FUXA HMI to OpenPLC; control the process from the HMI
3. Capture Modbus TCP traffic in Wireshark; identify read/write function codes
4. Nmap scan of lab network; inventory devices and open ports
5. Deploy MOTH honeypot; log connection attempts
6. Write up: IT vs OT differences, Purdue model levels, one real OT incident summary

## Interview answers this lab gives me
- "What is the difference between IT and OT security?"
- "What is a PLC / HMI / SCADA?"
- "Why can't you just patch OT systems like office PCs?"
- "What is the Purdue model?"

## Rules
Simulated/lab environment only. Never scan or test real industrial systems.
