# Authentication-Failure and Account-Lockout Event Analysis

**Student Name:** Vansh Saxena  
**Training:** HCL Cyber Analyst Training  
**Project Title:** Authentication-Failure and Account-Lockout Event Analysis

## Abstract

This project implements a small SOC investigation workflow for Windows authentication telemetry. It accepts exported Security events, normalizes relevant event IDs, detects repeated authentication failures and account lockouts using configurable rules, and presents counts, timelines, alerts, and downloadable reports. The bundled datasets are explicitly simulated for reproducible development and are not evidence from a Windows VM. Inspection confirmed the existing isolated VirtualBox guests and Windows Security records in SRV1. AD DS and DNS roles are installed; promotion and actual log analysis remain pending. See [project status](../PROJECT_STATUS.md) for the exact validation boundary.

## 1. Introduction

Authentication logs help analysts investigate user access, failed credentials, and account lockouts. Large event volumes and inconsistent fields make it useful to normalize records and apply simple, explainable triage rules. This project focuses on a controlled training lab and event IDs 4624, 4625, 4740, 4771, and 4776.

## 2. Problem statement

Manual review of authentication events can make repeated failures and lockout sequences difficult to identify. A lightweight, repeatable workflow is needed to import Windows exports, summarize activity, highlight patterns for review, and retain event details for investigation.

## 3. Objectives

- Import CSV, JSON/JSONL, and optional EVTX exports.
- Normalize event identifiers, timestamps, accounts, sources, logon types, and host context.
- Detect threshold-based failures and event 4740 lockouts without asserting malicious intent.
- Offer search, filtering, timeline and summary metrics in a local dashboard.
- Export normalized CSV and a concise HTML investigation report.
- Document a safe isolated lab approach and its limitations.

## 4. System requirements

Windows host, Python 3.10+, VirtualBox with existing Windows Server and Client guests for lab validation, 16 GB RAM recommended for the two guests, and dependencies listed in `requirements.txt`. AD DS is optional for demonstrating basic 4624/4625 events but is needed for representative domain lockout/Kerberos validation.

## 5. Existing and proposed systems

The manual baseline is Event Viewer inspection and ad hoc filtering. The proposed workflow imports short, bounded exports into a local Python analyzer, normalizes fields, applies documented rules, and supplies an analyst-facing summary while retaining event-level details. It complements rather than replaces Windows auditing, SIEM correlation, or incident response procedures.

## 6. System architecture

Windows Server/Client Security logs are exported as CSV with original XML or saved as EVTX. `event_parser` maps source fields to a stable schema and converts timestamps to UTC. `detection_rules` groups failures per account in a time window and recognizes 4740. Streamlit displays aggregate and event data. `report_generator` creates CSV and HTML outputs. See [Architecture](Architecture.md).

## 7. Methodology

1. Inspect host, VirtualBox registry, guest networking, Windows editions, and audit policy.
2. Use existing VMs on an isolated internal network; configure a lab domain only if supported and required.
3. Generate bounded activity with disposable authorized accounts.
4. Export Security events with original XML and preserve the source EVTX.
5. Normalize UTC timestamps and relevant fields; retain missing values as `Unknown`.
6. Apply configurable failure threshold/window and lockout rule.
7. Review alerts against surrounding success/failure context and produce a report.

## 8. Virtual lab setup

The observed topology is an isolated VirtualBox Internal Network named `LabNet`, connecting existing `SRV1` (Windows Server 2022 Standard Evaluation) and `client` (Windows 10 64-bit). Both guests have 4 GB RAM and 2 CPUs; SRV1 has a current Snapshot 1. SRV1 boots as `Server1` with guest IP `192.168.10.10`. AD DS and DNS roles were installed after user approval. Promotion to a new `hcllab.test` forest awaits direct user entry of a DSRM password in the VM. The client reached the Windows screen but awaits a manual sign-in. Guest disks, snapshot, and network settings were not changed; see [Installation Guide](Installation_Guide.md).

## 9. Implementation

The Python modules implement import/normalization, detection, statistics, CLI and dashboard reporting. The PowerShell collection script filters the Security log by relevant event IDs and includes `ToXml()` per event to preserve named event fields. Helper scripts inspect environment and guide bounded lab tests; sensitive/privileged guest changes are interactive by design.

### Detection rules

- At least five failures (4625, 4771, 4776) for an account within ten minutes: Medium alert; ten or more: High. Both values can be configured.
- Each 4740: Medium lockout alert.
- 4624 success is counted and displayed as context, not an alert.

The detector is intentionally simple; benign mistyped passwords, stale services, and shared sources can trigger alerts. It does not correlate password spraying across many users, geolocate addresses, or prove actor intent.

## 10. Testing and results

Automated unit tests are included for event parsing, event ID filtering, missing fields, UTC timestamp conversion, threshold/window behavior, lockout detection, statistics, and report output. The latest recorded run passed all 11 tests. The dashboard upload workflow has also been exercised by the user with the supplied scenario CSVs. Actual VM validation is still incomplete: the inspected Security records have not been exported or analyzed, and no actual Windows event finding is asserted.

## 11. Screenshots and evidence

One real screenshot, `screenshots/02_server_manager_actual.jpg`, shows the running SRV1 Server Manager screen. It is not evidence of AD DS or authentication-event detection. Other VM and dashboard evidence is still pending. The exact capture list and instructions are in [Screenshot Evidence](Screenshot_Evidence.md).

## 12. Limitations

Audit policy and event versions affect fields; source address can be missing. The sample is simulated. Actual authentication events are not exported, promotion to the `hcllab.test` forest is pending, and the Windows client has not been signed in or joined to a domain. Rule thresholds need adaptation to local usage. HTML is a summary, not a full forensic chain of custody. Protect exported authentication telemetry.

## 13. Future scope

Add password-spray correlation, service-account baselining, richer event-specific field maps, XML schema fixtures from real exports, signed/hashed evidence manifests, SQLite case storage, and integration with a SIEM after validation on an authorized lab dataset.

## 14. Conclusion

The local application provides a working foundation for transparent authentication-event triage and reporting, and the user has verified that the scenario CSVs can be uploaded. The remaining project milestone is lab integration, capture and analysis of actual Windows exports, and corresponding screenshot evidence. Until then, the demonstrated detection results come from labelled simulated data.

## 15. References

- Microsoft Learn, [Audit Logon](https://learn.microsoft.com/windows/security/threat-protection/auditing/audit-logon)
- Microsoft Learn, [Audit Account Lockout](https://learn.microsoft.com/windows/security/threat-protection/auditing/audit-account-lockout)
- Microsoft Learn, [Event 4625: An account failed to log on](https://learn.microsoft.com/windows/security/threat-protection/auditing/event-4625)
- Microsoft Learn, [Event 4740: A user account was locked out](https://learn.microsoft.com/windows/security/threat-protection/auditing/event-4740)
- Oracle, [VirtualBox User Manual](https://www.virtualbox.org/manual/)
