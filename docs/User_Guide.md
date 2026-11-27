# User guide

1. Start Streamlit with `streamlit run app/dashboard.py`.
2. In the sidebar, upload an exported CSV/JSON/JSONL/EVTX. For a quick demonstration, click **Download simulated sample CSV** and upload that file, or check **Use sample training data (simulated)**. The app opens with no sample selected, so it is ready for an upload.
3. Set a repeated failure count and window appropriate for the lab policy.
4. Review headline counts, timeline, top accounts/sources, and alerts. Filter alerts by severity/account/source; expand the event search to inspect normalized rows and a selected record.
5. Download the normalized CSV and HTML investigation report. Use original EVTX alongside the report for incident handling.

CLI: `python -m app.analyzer input.csv --threshold 5 --window 10 --out reports`. Usernames and source addresses may be absent or represented as `Unknown`. Successful logons are retained for context but not treated as suspicious by default.

Three upload-ready scenario files are in `data/sample/`: `normal_activity.csv` should produce no alerts, `repeated_failures.csv` should produce one repeated-failure alert, and `account_lockouts.csv` should produce two lockout alerts. Each contains simulated records, not Windows evidence. Real Windows events are not pre-populated in the repository; create them in the authorized lab and export them with `scripts/export_security_logs.ps1` to `data/raw/security-auth-events.csv` (run elevated on the event source).
