# Screenshot evidence

Four actual screenshots are captured:

- [02_server_manager_actual.jpg](../screenshots/02_server_manager_actual.jpg): SRV1 Server Manager.
- [03_server_ad_ds_actual.jpg](../screenshots/03_server_ad_ds_actual.jpg): AD DS server list, with SRV1 online.
- [04_server_domain_membership_actual.jpg](../screenshots/04_server_domain_membership_actual.jpg): Local Server page listing `hcllab.test`.
- [05_client_desktop_actual.jpg](../screenshots/05_client_desktop_actual.jpg): signed-in Windows client desktop.

An owner-supplied dashboard demonstration capture is also included at [01_dashboard_upload_verified.png](../screenshots/01_dashboard_upload_verified.png). It shows a simulated training CSV and is not Windows VM evidence. The PDF enlarges this dashboard capture and adds close-up crops for readability.

These images show real VM screens; they do not yet evidence a client domain join or analyzed Windows authentication events. Additional real screenshots remain to be captured after lab validation. Save them under `screenshots/`:

| Filename | Capture | Requirement evidenced |
| --- | --- | --- |
| `01_environment_inspection.png` | PowerShell showing Python, PowerShell, VBoxManage and VM list | Environment |
| `06_server_network_configuration.png` | Server `Get-NetIPConfiguration` and AD DS state | Server lab config |
| `07_client_network_configuration.png` | Client IP/DNS and domain membership | Client config |
| `08_authentication_event_generation.png` | Disposable-account bounded test procedure (no password visible) | Event generation |
| `09_windows_security_event_logs.png` | Event Viewer filtered to relevant IDs | Raw event validation |
| `10_log_export.png` | Export command and sanitized output path/count | Collection |
| `11_python_analysis_output.png` | CLI output for actual collected export | Detection |
| `12_dashboard_overview.png` | Dashboard metrics with sample/real-source label visible | Dashboard |
| `13_detection_alerts.png` | Alert table and configured threshold | Rule behavior |
| `14_investigation_report.png` | HTML report opened in browser | Reporting |
| `15_final_project_demonstration.png` | End-to-end lab/dashboard state | Final demo |

The current actual screenshot set documents server role installation and promotion, plus client sign-in. VM metadata inspection confirmed both Windows guests use the isolated Internal Network `LabNet`. Capture the remaining rows from real UI states; the sample CSVs are not Windows evidence.

Windows screenshot: open the specified screen and press **Win+Shift+S**, select the region, then save from Snipping Tool to this folder with the filename above. Keep passwords, personal usernames, host IPs, and unrelated notifications out of frame. Record whether the data is simulated or actual. Screenshots taken by the student are actual evidence; don't label the illustrative sample as a VM capture.
