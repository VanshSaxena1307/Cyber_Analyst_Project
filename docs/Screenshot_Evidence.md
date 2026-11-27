# Screenshot evidence

One actual screenshot is captured: [02_server_manager_actual.jpg](../screenshots/02_server_manager_actual.jpg). It shows the running SRV1 guest with Server Manager open. It does not show authentication events or prove AD DS is configured. Additional real screenshots remain to be captured after completing the VM setup. Save them under `screenshots/`:

| Filename | Capture | Requirement evidenced |
| --- | --- | --- |
| `01_environment_inspection.png` | PowerShell showing Python, PowerShell, VBoxManage and VM list | Environment |
| `02_virtualbox_vm_configuration.png` | VirtualBox VM list and each guest's network settings | Existing VM configuration |
| `03_server_network_configuration.png` | Server `Get-NetIPConfiguration` and AD DS state | Server lab config |
| `04_client_network_configuration.png` | Client IP/DNS and domain membership | Client config |
| `05_authentication_event_generation.png` | Disposable-account bounded test procedure (no password visible) | Event generation |
| `06_windows_security_event_logs.png` | Event Viewer filtered to relevant IDs | Raw event validation |
| `07_log_export.png` | Export command and sanitized output path/count | Collection |
| `08_python_analysis_output.png` | CLI output for actual collected export | Detection |
| `09_dashboard_overview.png` | Dashboard metrics with sample/real-source label visible | Dashboard |
| `10_detection_alerts.png` | Alert table and configured threshold | Rule behavior |
| `11_investigation_report.png` | HTML report opened in browser | Reporting |
| `12_final_project_demonstration.png` | End-to-end lab/dashboard state | Final demo |

Current screenshot evidence requirement: `02_server_manager_actual.jpg` records the actual server desktop, while VM metadata inspection confirmed both Windows guests use the isolated Internal Network `LabNet`. Capture the remaining rows from real UI states; the sample CSVs are not Windows evidence.

Windows screenshot: open the specified screen and press **Win+Shift+S**, select the region, then save from Snipping Tool to this folder with the filename above. Keep passwords, personal usernames, host IPs, and unrelated notifications out of frame. Record whether the data is simulated or actual. Screenshots taken by the student are actual evidence; don't label the illustrative sample as a VM capture.
