# Project Status

Last updated: 2026-11-27

## Environment inspection

- Repository initially contained only README and Git metadata; branch `main`, initial commit `367995f`, clean at start.
- Python 3.12.10 available. PowerShell 7.6.9 available.
- VirtualBox executable found at `C:\Program Files\Oracle\VirtualBox\VBoxManage.exe`; COM enumeration failed with `E_ACCESSDENIED`, so guest names/states/configuration are unknown.
- Host Security log query failed with unauthorized access. AD DS is not available for inspection from this host session.
- Streamlit, pytest, and python-evtx were not installed at initial inspection. pandas was present but is not used by the project.
- Follow-up VirtualBox GUI/config inspection found three guests: `SRV1` (Windows Server 2022 Standard Evaluation, 4 GB RAM, 2 CPUs, current Snapshot 1), `client` (Windows 10 64-bit, 4 GB RAM, 2 CPUs), and Kali. Server and client adapters are both enabled on Internal Network `LabNet`.
- SRV1 is `Server1`, guest IP `192.168.10.10`, and booted from its existing snapshot disk. The client VM booted to the Windows 10 screen. Both VMs are currently running.
- Initial inspection showed Active Directory Domain Services and DNS Server unchecked. After the user's approval, both roles installed successfully on SRV1. The AD DS promotion wizard is open and waiting for the user to enter the forest name `hcllab.test` and a DSRM password directly in the guest. The client still needs a manual Windows sign-in; no credentials were entered.
- Event Viewer opened on SRV1 and showed about 1,450 Security records. Event ID filtering could not be entered through the nested VM console. No log export has been captured.
- Actual screenshot `screenshots/02_server_manager_actual.jpg` captures the running SRV1 Server Manager screen. No guest settings, disks, snapshots, roles, or network adapters have been changed.

## Deliverables

- [x] Python parser, normalized schema, transparent threshold and lockout detections, CLI, Streamlit dashboard, CSV and HTML report generation.
- [x] Labelled simulated sample data; no real event records or credentials invented.
- [x] Added three upload-ready simulated scenarios (normal, repeated failures, lockouts); dashboard opens with no sample selected and offers each CSV for download. User uploaded and checked the files; upload processing works.
- [x] Safe inspection/collection/lab helper PowerShell scripts.
- [x] Project report, architecture, setup, usage, testing, troubleshooting, screenshot guidance.
- [x] Unit tests authored.
- [x] Unit tests executed: `python -m pytest -q` — **11 passed**.
- [x] CLI sample analysis executed: 8 events, 1 success, 6 failures, 1 lockout, 2 review alerts; CSV and HTML reports generated.
- [x] Python compile check passed (`python -m compileall -q app tests`).
- [ ] Live Streamlit browser/runtime validation (smoke harness did not complete in this environment).
- [x] AD DS and DNS roles installed successfully on SRV1 after user confirmation.
- [ ] Promote SRV1 to a domain controller; user must enter the DSRM password in the guest. The domain name is planned as `hcllab.test`.
- [ ] Manual sign-in to the Windows client and domain join/network validation.
- [ ] Actual Windows Security log export and analyzer validation.
- [x] Initial actual screenshot captured; further event, client, and dashboard evidence remains to be collected.
- [x] Final ZIP created at `Authentication-Failure-and-Account-Lockout-Event-Analysis.zip`.
- [x] Project committed locally as `1f99d94` (`Build authentication event analysis project`). No push was attempted.

## Safety and blockers

No VM disks, existing snapshot, or network adapters were changed. AD DS and DNS roles were installed on SRV1 with the user's action-time approval. Domain controller promotion awaits the user entering the DSRM password in the VM; client sign-in also remains manual. The guests are powered on.
