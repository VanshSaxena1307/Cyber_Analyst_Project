"""Command-line analysis entry point."""
import argparse
from pathlib import Path
from .event_parser import load_events
from .detection_rules import detect, statistics
from .report_generator import events_csv, html_report


def analyze(path, threshold=5, window=10):
    events = load_events(path)
    alerts = detect(events, threshold, window)
    return events, alerts, statistics(events, alerts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="CSV, JSON, JSONL, or EVTX input")
    parser.add_argument("--out", default="reports")
    parser.add_argument("--threshold", type=int, default=5)
    parser.add_argument("--window", type=int, default=10)
    args = parser.parse_args()
    events, alerts, stats = analyze(args.input, args.threshold, args.window)
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    (out / "normalized_events.csv").write_text(events_csv(events), encoding="utf-8-sig")
    source = str(args.input)
    if "sample" in source.replace("\\", "/").lower():
        source = f"SIMULATED TRAINING DATA — {source}"
    (out / "investigation_report.html").write_text(html_report(events, alerts, stats, source), encoding="utf-8")
    print(f"Events: {stats['total']} | success: {stats['success']} | failures: {stats['failed']} | lockouts: {stats['lockouts']} | alerts: {stats['alert_count']}")
    for alert in alerts: print(f"[{alert['severity']}] {alert['timestamp']} {alert['rule']} — {alert['username']}: {alert['summary']}")
    print(f"Reports written to {out.resolve()}")


if __name__ == "__main__": main()
