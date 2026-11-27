# Installation and lab setup

## Application prerequisites

Windows 10/11 or Server with Python 3.10+ and network access for initial package installation. From the repository root:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest
streamlit run app/dashboard.py
```

Alternatively run `scripts/run_project.ps1`. For offline analysis use `python -m app.analyzer path\to\export.csv --out reports`.

## Safe VM configuration checklist

1. Run `scripts/environment_check.ps1` and record the Windows editions, VM names, states, adapter modes, and current domain without recording secrets. This project was verified with SRV1 and a Windows client on the isolated VirtualBox network `LabNet`.
2. Open VirtualBox Manager and inspect each VM's **Settings → Network** and **System**. Record existing settings before changes. Do not delete snapshots or disks.
3. For isolation, power off guests cleanly, then attach one adapter per guest to the same **Internal Network**, with the same network name. Keep host networking disconnected from that segment. Keep a second NAT adapter only if required for package updates, and disconnect it during the exercise.
4. Assign a static server IPv4 address and client address in the same private subnet. If using AD DS, point client DNS to the server's static address. Confirm `ping` where firewall rules permit and `Resolve-DnsName` for the domain.
5. Confirm whether the Server edition supports AD DS. For this project, AD DS and DNS roles were installed on the existing SRV1 after user approval, and it was promoted to `hcllab.test`. Set the client DNS server to SRV1 (`192.168.10.10`) on the isolated subnet, then join the client to `hcllab.test` using an authorized domain account. Keep the DSRM password out of scripts and chat. The provided script does not promote automatically.
6. Create one disposable standard domain test user in AD Users and Computers; use a long random lab-only password, do not save it to this repository. Configure a modest lockout policy (for example threshold 5, duration 15 minutes, reset counter 15 minutes) through Group Policy. Never use your personal or real domain account.
7. Join the client interactively through **Settings → System → About → Domain or workgroup → Change**, authenticate with a delegated lab admin, reboot, and verify with `whoami /upn` and `nltest /dsgetdc:hcllab.test`.
8. On the server, enable relevant Audit Logon, Credential Validation, and Kerberos Authentication subcategories through Local Security Policy / Group Policy. Export a short time range with `scripts/export_security_logs.ps1` from elevated PowerShell on the event source.
9. Execute only a few intentionally incorrect attempts against the disposable account. A lockout occurs only after the configured threshold. Unlock via Active Directory Users and Computers, then create one authorized successful logon. Export and analyze the log.

The configuration scripts are intentionally cautious and mostly read-only. They do not assign IPs, alter VM adapters, create passwords/users, promote a domain controller, or join a domain unattended. These operations depend on actual guest edition, topology, and admin credentials, unavailable to this host session.

## Collection

Run `scripts/export_security_logs.ps1 -Since (Get-Date).AddHours(-2) -OutputPath .\data\raw\auth.csv` in elevated PowerShell on the relevant Windows machine. This exports the original event XML as a CSV column so the parser can extract named EventData fields. Treat exports as sensitive; the raw directory is git-ignored. Export EVTX through Event Viewer **Save All Events As** when preserving original evidence.

## Current VM state and remaining client join

SRV1 is the domain controller/DNS server for `hcllab.test` at `192.168.10.10`; both VMs are on the isolated `LabNet`. The Windows client is signed in locally and currently shows **Unidentified network / No Internet**. On the client, open **Settings → Network & Internet → Ethernet → Change adapter options**, right-click **Ethernet → Properties → Internet Protocol Version 4 (TCP/IPv4) → Properties**. Match the server's subnet mask (the typical lab setting is `255.255.255.0`); set an unused client address such as `192.168.10.20`, leave gateway blank, and set preferred DNS to `192.168.10.10`. Do not change the server IP. Confirm DNS resolves `hcllab.test`, then open **Settings → System → About → Domain or workgroup → Change**, select **Domain**, enter `hcllab.test`, and supply authorized domain administrator credentials directly in the Windows prompt. Restart the client. Never put passwords in chat or this repository.
