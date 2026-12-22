#!/bin/bash
# Lab 04 - Linux hardening check (read-only)
echo "== SSH =="; grep -E "^(PermitRootLogin|PasswordAuthentication)" /etc/ssh/sshd_config 2>/dev/null || echo "sshd_config not readable"
echo "== Failed logins (last) =="; lastb 2>/dev/null | head -5 || echo "no lastb data"
echo "== Listening ports =="; ss -tuln 2>/dev/null | head -20
echo "== Users with UID 0 =="; awk -F: '$3==0{print $1}' /etc/passwd
