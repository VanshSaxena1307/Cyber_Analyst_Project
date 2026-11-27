"""Streamlit SOC-style dashboard for Windows authentication exports."""
from pathlib import Path
import streamlit as st
from app.detection_rules import detect, statistics
from app.report_generator import events_csv, html_report
from app.dashboard_data import load_dashboard_data

st.set_page_config(page_title="Authentication Event Analysis", page_icon="🛡️", layout="wide")
st.title("🛡️ Authentication Event Analysis")
st.caption("SOC investigation workspace · Windows Security events · alerts are review leads, not verdicts")
with st.sidebar:
    st.header("Analysis input")
    uploaded = st.file_uploader("Windows event export (CSV, JSON, JSONL, EVTX)", type=["csv", "json", "jsonl", "ndjson", "evtx"])
    if uploaded is None:
        use_sample = st.checkbox("Use built-in training sample (simulated)", value=False)
    else:
        use_sample = False
        st.caption("Uploaded file selected. This file is being analyzed; remove it with × to choose another.")
    st.caption("Upload a downloaded scenario CSV to compare how the detections change.")
    samples = [
        ("Download scenario 1 — normal", "data/sample/normal_activity.csv"),
        ("Download scenario 2 — repeated failures", "data/sample/repeated_failures.csv"),
        ("Download scenario 3 — account lockouts", "data/sample/account_lockouts.csv"),
    ]
    for label, path in samples:
        sample_path = Path(path)
        if sample_path.exists():
            st.download_button(label, sample_path.read_bytes(), file_name=sample_path.name, mime="text/csv")
    threshold = st.number_input("Failure threshold per account", 2, 100, 5)
    window = st.number_input("Window (minutes)", 1, 1440, 10)
try:
    events, source = load_dashboard_data(uploaded, use_sample)
except Exception as exc:
    st.error(f"Could not load input: {exc}"); st.stop()
alerts = detect(events, int(threshold), int(window)); stats = statistics(events, alerts)
if not events: st.info("Upload a Windows event export or enable the simulated training sample.")
c = st.columns(5)
for col, label, value in zip(c, ["Total events", "Successful", "Failed", "Lockouts", "Review alerts"], [stats['total'], stats['success'], stats['failed'], stats['lockouts'], stats['alert_count']]): col.metric(label, value)
st.subheader("Authentication timeline")
if events:
    by_day = {}
    for e in events:
        if e.get("timestamp"):
            day = e["timestamp"][:10]; by_day.setdefault(day, {"Success":0,"Failure":0,"Lockout":0})
            if e["event_id"] == 4624: by_day[day]["Success"] += 1
            elif e["event_id"] == 4740: by_day[day]["Lockout"] += 1
            else: by_day[day]["Failure"] += 1
    if by_day: st.bar_chart(by_day)
    left, right = st.columns(2)
    with left: st.subheader("Most affected accounts"); st.dataframe([{"Account":k,"Events":v} for k,v in stats["top_accounts"]], use_container_width=True)
    with right: st.subheader("Observed sources"); st.dataframe([{"Source":k,"Events":v} for k,v in stats["top_sources"]], use_container_width=True)
st.subheader("Detection alerts")
if alerts:
    severities = ["All", "High", "Medium"]
    severity = st.selectbox("Severity", severities)
    account_query = st.text_input("Filter account or source")
    filtered = [a for a in alerts if (severity == "All" or a["severity"] == severity) and account_query.casefold() in (a["username"]+a["source"]).casefold()]
    st.dataframe(filtered, use_container_width=True, hide_index=True)
else: st.info("No configured rules matched the current dataset.")
with st.expander("Search and inspect normalized events"):
    q = st.text_input("Search account, source, event ID, or message")
    selected = [e for e in events if q.casefold() in str(e).casefold()]
    st.dataframe(selected, use_container_width=True, hide_index=True)
    if selected: st.json(selected[-1])
if events:
    st.subheader("Investigation report")
    st.download_button("Download normalized events CSV", events_csv(events).encode("utf-8-sig"), "normalized_events.csv", "text/csv")
    st.download_button("Download investigation report HTML", html_report(events, alerts, stats, source).encode(), "investigation_report.html", "text/html")
st.caption(f"Source: {source} · Analysis period: {stats['period_start'] or 'unknown'} to {stats['period_end'] or 'unknown'} (UTC)")
