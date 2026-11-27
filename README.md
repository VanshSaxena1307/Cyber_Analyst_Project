# Authentication-Failure and Account-Lockout Event Analysis

A local SOC-style tool for importing Windows Security log exports, normalizing authentication events, applying transparent threshold rules, and producing investigation reports. Built for the HCL Cyber Analyst Training project.

**Student:** Vansh Saxena

**Data safety:** `data/sample/` contains explicitly simulated records. No credentials or VM images belong in this repository.

## Quick start

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest
streamlit run app/dashboard.py
```

Upload an exported Windows Security CSV/JSON/JSONL/EVTX from the sidebar. For upload practice, download one of the three scenario CSVs offered there (normal activity, repeated failures, or account lockouts). These are simulated training data. Configure the repeated-failure threshold and window in the sidebar. Use the download buttons to export the report and normalized CSV. To analyze without the dashboard:

```powershell
python -m app.analyzer data/sample/auth_events.json --out reports
```

## Windows lab

Read [the installation guide](docs/Installation_Guide.md) and [the lab architecture](docs/Architecture.md) first. The scripts inspect and support a small, isolated VirtualBox lab. Inspection found `SRV1` (Windows Server 2022) and a Windows 10 client on the internal network `LabNet`; the server is `Server1` at `192.168.10.10`. AD DS and DNS roles are installed, and SRV1 is promoted to `hcllab.test`. The client still needs DNS/network configuration and a domain join. No guest disks, snapshots, or network adapters have been changed. See [project status](PROJECT_STATUS.md) for remaining lab work.

## Documentation

- [Project report](docs/Project_Report.md)
- [Installation guide](docs/Installation_Guide.md)
- [User guide](docs/User_Guide.md)
- [Testing](docs/Testing.md)
- [Troubleshooting](docs/Troubleshooting.md)
- [Screenshot evidence](docs/Screenshot_Evidence.md)
- [Progress tracker](PROJECT_STATUS.md)

## Submission PDF

The complete illustrated project report is available at `output/pdf/Authentication-Failure-and-Account-Lockout-Event-Analysis_Project_Report.pdf`. Rebuild it with `python scripts/build_project_pdf.py` (ReportLab and Pillow are required). It documents the application's capabilities, upload scenarios, verification results, lab status, dashboard close-ups, and genuine VM screenshots. It clearly identifies simulated data and the unfinished client join/real-log validation.

## Input formats

- CSV exported with `scripts/export_security_logs.ps1` (Windows Event XML is included per row)
- JSON array or JSON Lines containing normalized `event_id`, `timestamp`, `username`, `source`, `logon_type`, `computer`, and `message` fields
- EVTX when the optional `python-evtx` dependency is installed

Threshold alerts are investigative leads, not proof of compromise. Review event context and validate account ownership before escalation.
