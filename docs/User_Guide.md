# User guide

1. Start Streamlit with `streamlit run app/dashboard.py`.
2. Upload CSV/JSON/JSONL/EVTX in the sidebar. Select the simulated sample only for training; the dashboard marks it conspicuously.
3. Set a repeated failure count and window appropriate for the lab policy.
4. Review headline counts, timeline, top accounts/sources, and alerts. Filter alerts by severity/account/source; expand the event search to inspect normalized rows and a selected record.
5. Download the normalized CSV and HTML investigation report. Use original EVTX alongside the report for incident handling.

CLI: `python -m app.analyzer input.csv --threshold 5 --window 10 --out reports`. Usernames and source addresses may be absent or represented as `Unknown`. Successful logons are retained for context but not treated as suspicious by default.
