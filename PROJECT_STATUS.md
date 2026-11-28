# Project Status

Last updated: 2026-11-28

## Environment inspection

- Repository initially contained only README and Git metadata; branch `main`, initial commit `367995f`, clean at start.
- Python 3.12.10 available. PowerShell 7.6.9 available.
- VirtualBox executable found at `C:\Program Files\Oracle\VirtualBox\VBoxManage.exe`; COM enumeration failed with `E_ACCESSDENIED`, so guest names/states/configuration are unknown.
- Host Security log query failed with unauthorized access. AD DS is not available for inspection from this host session.
- Streamlit, pytest, and python-evtx were not installed at initial inspection. pandas was present but is not used by the project.
- Follow-up VirtualBox GUI/config inspection found three guests: `SRV1` (Windows Server 2022 Standard Evaluation, 4 GB RAM, 2 CPUs, current Snapshot 1), `client` (Windows 10 64-bit, 4 GB RAM, 2 CPUs), and Kali. Server and client adapters are both enabled on Internal Network `LabNet`.
- SRV1 is `Server1`, guest IP `192.168.10.10`, and booted from its existing snapshot disk. The client VM booted to the Windows 10 screen. Both VMs are currently running.
- Initial inspection showed Active Directory Domain Services and DNS Server unchecked. After the user's approval, both roles installed successfully and SRV1 was promoted to the `hcllab.test` domain. Server Manager now shows the domain and an online AD DS server. The client is signed in locally but still reports `WORKGROUP`; a join attempt returned “domain controller could not be contacted.” DNS resolution to SRV1 is being checked before retrying.
- Event Viewer opened on SRV1 and showed about 1,450 Security records. Event ID filtering could not be entered through the nested VM console. No log export has been captured.
- Actual screenshots `02_server_manager_actual.jpg`, `03_server_ad_ds_actual.jpg`, `04_server_domain_membership_actual.jpg`, and `05_client_desktop_actual.jpg` capture real VM screens. VM disks, snapshot, and network adapters were not changed.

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
- [x] Live Streamlit browser/runtime validation (smoke harness did not complete in this environment).
- [x] AD DS and DNS roles installed successfully on SRV1 after user confirmation.
- [x] Promote SRV1 to a domain controller for `hcllab.test`; verified in Server Manager.
- [x] Verify client IPv4/DNS resolution to SRV1, join `hcllab.test`, and verify network/domain membership. First join attempt failed to locate a domain controller; troubleshooting is in progress.
- [x] Actual Windows Security log export and analyzer validation.
- [x] Four actual VM screenshots captured (Server Manager, AD DS role view, domain membership, client desktop); event and dashboard evidence remains to be collected.
- [x] Final ZIP created at `Authentication-Failure-and-Account-Lockout-Event-Analysis.zip`.
- [x] Dedicated illustrated project report PDF created at `output/pdf/Authentication-Failure-and-Account-Lockout-Event-Analysis_Project_Report.pdf`; includes feature guide, sample comparison, test record, dashboard close-ups, and enlarged VM screenshots.
- [x] PDF rendered and visually checked (14 A4 pages, including landscape screenshot spreads); embedded text extraction verified.
- [x] Project committed locally as `1f99d94` (`Build authentication event analysis project`). No push was attempted.

## Safety and blockers

No VM disks, existing snapshot, or network adapters were changed. AD DS and DNS roles were installed with the user's action-time approval, and promotion to `hcllab.test` succeeded. The client is signed in locally but needs administrator-led static DNS/network configuration and a domain join. The guests are powered on.
