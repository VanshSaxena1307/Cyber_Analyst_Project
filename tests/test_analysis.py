import json
from pathlib import Path
from app.event_parser import normalize_event, load_events, parse_timestamp
from app.detection_rules import detect, statistics
from app.report_generator import events_csv, html_report
from app.dashboard_data import load_dashboard_data

SAMPLE = Path(__file__).parents[1] / "data/sample/auth_events.json"

def test_sample_is_explicit_and_loads():
    raw = json.loads(SAMPLE.read_text())
    assert "SIMULATED" in raw["dataset_label"]
    assert len(load_events(SAMPLE)) == 8

def test_dashboard_sample_data_loader():
    events, source = load_dashboard_data(use_sample=True)
    assert len(events) == 8 and "SIMULATED" in source
    assert load_dashboard_data() == ([], "No data selected")

def test_upload_ready_csv_sample():
    csv_sample = Path(__file__).parents[1] / "data/sample/training_simulated_events.csv"
    events = load_events(csv_sample)
    assert len(events) == 8
    assert all("SIMULATED" in e["message"] for e in events)

def test_comparison_scenarios_produce_different_findings():
    root = Path(__file__).parents[1] / "data/sample"
    normal = load_events(root / "normal_activity.csv")
    failures = load_events(root / "repeated_failures.csv")
    lockouts = load_events(root / "account_lockouts.csv")
    assert len(normal) == 5 and detect(normal) == []
    assert [a["rule"] for a in detect(failures)] == ["Repeated authentication failures"]
    assert [a["rule"] for a in detect(lockouts)] == ["Account lockout", "Account lockout"]

def test_event_parsing_missing_fields_and_ids():
    row = normalize_event({"EventID": "4625", "TimeCreated": "2026-10-05T09:00:00Z", "TargetUserName": "alice"})
    assert row["username"] == "alice" and row["source"] == "Unknown" and row["logon_type"] is None
    assert normalize_event({"event_id": 9999}) is None

def test_event_xml_field_extraction():
    xml = '''<Event xmlns="http://schemas.microsoft.com/win/2004/08/events/event"><System><Provider Name="Microsoft-Windows-Security-Auditing"/><EventID>4625</EventID><TimeCreated SystemTime="2026-10-05T09:00:00.000Z"/><EventRecordID>42</EventRecordID><Computer>LAB-DC</Computer></System><EventData><Data Name="TargetUserName">alice</Data><Data Name="IpAddress">192.0.2.5</Data><Data Name="LogonType">3</Data></EventData></Event>'''
    event = normalize_event({"xml": xml})
    assert event["event_id"] == 4625 and event["username"] == "alice"
    assert event["source"] == "192.0.2.5" and event["logon_type"] == 3
    assert event["computer"] == "LAB-DC" and event["record_id"] == "42"

def test_csv_multiline_event_xml():
    import csv, io
    xml = '<Event xmlns="http://schemas.microsoft.com/win/2004/08/events/event">\n<System><EventID>4625</EventID></System>\n</Event>'
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=["xml"]); writer.writeheader(); writer.writerow({"xml": xml})
    assert normalize_event(next(csv.DictReader(io.StringIO(output.getvalue()))))["event_id"] == 4625

def test_timestamp_timezone_and_bad_values():
    assert parse_timestamp("2026-01-01T01:00:00+01:00") == "2026-01-01T00:00:00+00:00"
    assert parse_timestamp("not a timestamp") is None

def test_repeated_failure_and_lockout_rules():
    events = load_events(SAMPLE)
    alerts = detect(events, 5, 10)
    assert [a["rule"] for a in alerts].count("Repeated authentication failures") == 1
    assert [a["rule"] for a in alerts].count("Account lockout") == 1
    assert statistics(events, alerts)["failed"] == 6

def test_threshold_and_window_are_configurable():
    events = load_events(SAMPLE)
    assert not any(a["rule"] == "Repeated authentication failures" for a in detect(events, 6, 10))
    assert not any(a["rule"] == "Repeated authentication failures" for a in detect(events, 5, 2))

def test_report_and_csv_escape_and_generate():
    events = load_events(SAMPLE); alerts = detect(events); stats = statistics(events, alerts)
    report = html_report(events, alerts, stats, "SIMULATED")
    assert "SIMULATED" in report and "Limitations" in report and "Repeated authentication failures" in report
    assert "Investigation timeline" in report and "Event ID" in report
    assert "event_id" in events_csv(events) and events_csv(events).count("\n") == len(events) + 1
