# Architecture

```text
Windows Server / Client Security log
          │ Get-WinEvent, bounded lab logon activity
          ▼
Export CSV with original Event XML ── EVTX / CSV / JSON / JSONL
          │
          ▼
app/event_parser.py → UTC normalized events
          │
          ├── app/detection_rules.py → threshold and lockout review alerts
          ├── app/dashboard.py → local Streamlit investigation dashboard
          └── app/report_generator.py → normalized CSV and HTML report
```

For the smallest realistic demonstration, use an isolated Internal Network with the existing Server and Client. A domain controller gives representative AD lockout and Kerberos/NTLM events (4740, 4771, 4776); standalone local-account tests can demonstrate 4624/4625 but may not produce domain lockout semantics. Do not assume installed Windows editions or VM names; inspect first. No VM was changed during this build.

## Event scope

4624 successful logon; 4625 failed logon; 4740 account locked; 4771 Kerberos pre-authentication failure; 4776 NTLM credential validation failure. Actual field availability depends on event version, audit policy, and collector. Windows message text is retained for analyst context. The source is mapped where the event XML supplies it; absent values are `Unknown`.

## Detection logic

Events 4625, 4771, and 4776 are grouped by account in a sliding UTC window. At the configured threshold (default five in ten minutes), emit a Medium review alert; ten or more failures in the window are High. Every 4740 emits a Medium lockout alert. Duplicate burst alerts are suppressed until the count drops below threshold. This rule does not assert malicious intent. It does not currently correlate multiple account failures into a password-spray finding.
