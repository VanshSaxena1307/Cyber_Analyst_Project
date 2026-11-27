# Project Status

Last updated: 2026-11-27

## Environment inspection

- Repository initially contained only README and Git metadata; branch `main`, initial commit `367995f`, clean at start.
- Python 3.12.10 available. PowerShell 7.6.9 available.
- VirtualBox executable found at `C:\Program Files\Oracle\VirtualBox\VBoxManage.exe`; COM enumeration failed with `E_ACCESSDENIED`, so guest names/states/configuration are unknown.
- Host Security log query failed with unauthorized access. AD DS is not available for inspection from this host session.
- Streamlit, pytest, and python-evtx were not installed at initial inspection. pandas was present but is not used by the project.

## Deliverables

- [x] Python parser, normalized schema, transparent threshold and lockout detections, CLI, Streamlit dashboard, CSV and HTML report generation.
- [x] Labelled simulated sample data; no real event records or credentials invented.
- [x] Safe inspection/collection/lab helper PowerShell scripts.
- [x] Project report, architecture, setup, usage, testing, troubleshooting, screenshot guidance.
- [x] Unit tests authored.
- [x] Unit tests executed: `python -m pytest -q` — **9 passed**.
- [x] CLI sample analysis executed: 8 events, 1 success, 6 failures, 1 lockout, 2 review alerts; CSV and HTML reports generated.
- [x] Python compile check passed (`python -m compileall -q app tests`).
- [ ] Live Streamlit browser/runtime validation (smoke harness did not complete in this environment).
- [ ] Actual VM setup/network/domain validation (requires interactive VirtualBox access and guest administrator actions).
- [ ] Actual Windows Security log export and validation.
- [ ] Real screenshot evidence. None captured; `screenshots/` captures to be added manually.
- [x] Final ZIP created at `Authentication-Failure-and-Account-Lockout-Event-Analysis.zip` (rebuild after this tracker update).
- [ ] Git commit (repository `.git` metadata is read-only under current workspace permissions; approval may be needed).

## Safety and blockers

No VM changes were made; disks and settings remain untouched. VBoxManage access and Security log permissions were denied. Lab setup requires an interactive session and appropriate administrator privileges. Screenshots must be captured from real VM/application states; none are claimed to exist yet.
