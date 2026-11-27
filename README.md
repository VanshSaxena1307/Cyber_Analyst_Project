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

Upload an exported Windows Security CSV/JSON/JSONL/EVTX from the sidebar, or use the clearly labelled sample file. Configure the repeated-failure threshold and window in the sidebar. Use **Export report** to download HTML and normalized CSV. To analyze without the dashboard:

```powershell
python -m app.analyzer data/sample/auth_events.json --out reports
```

## Windows lab

Read [the installation guide](docs/Installation_Guide.md) and [the lab architecture](docs/Architecture.md) first. The scripts inspect and configure a small, isolated VirtualBox lab where possible. Run configuration scripts in elevated PowerShell only after reviewing the safety notes. They do not change VM disks or attempt to configure a domain controller automatically. The current environment could not read the Security log or enumerate registered VMs due to access denial; actual VM validation remains a manual requirement.

## Documentation

- [Project report](docs/Project_Report.md)
- [Installation guide](docs/Installation_Guide.md)
- [User guide](docs/User_Guide.md)
- [Testing](docs/Testing.md)
- [Troubleshooting](docs/Troubleshooting.md)
- [Screenshot evidence](docs/Screenshot_Evidence.md)
- [Progress tracker](PROJECT_STATUS.md)

## Input formats

- CSV exported with `scripts/export_security_logs.ps1` (Windows Event XML is included per row)
- JSON array or JSON Lines containing normalized `event_id`, `timestamp`, `username`, `source`, `logon_type`, `computer`, and `message` fields
- EVTX when the optional `python-evtx` dependency is installed

Threshold alerts are investigative leads, not proof of compromise. Review event context and validate account ownership before escalation.
