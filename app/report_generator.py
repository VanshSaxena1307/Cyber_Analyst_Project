"""HTML and normalized CSV investigation report generation."""
from __future__ import annotations
import csv
import html
import io
from datetime import datetime, timezone

TITLE = "Authentication-Failure and Account-Lockout Event Analysis"


def _esc(value): return html.escape(str(value if value not in (None, "") else "Unknown"))


def events_csv(events: list[dict]) -> str:
    buffer = io.StringIO(newline="")
    fields = ["timestamp", "event_id", "username", "source", "logon_type", "computer", "record_id", "message"]
    writer = csv.DictWriter(buffer, fieldnames=fields, extrasaction="ignore")
    writer.writeheader(); writer.writerows(events)
    return buffer.getvalue()


def html_report(events: list[dict], alerts: list[dict], stats: dict, data_source: str = "User-provided Windows event export") -> str:
    rows = "".join(f"<tr><td>{_esc(a.get('timestamp'))}</td><td>{_esc(a.get('severity'))}</td><td>{_esc(a.get('rule'))}</td><td>{_esc(a.get('username'))}</td><td>{_esc(a.get('source'))}</td><td>{_esc(a.get('summary'))}</td></tr>" for a in alerts)
    if not rows: rows = '<tr><td colspan="6">No configured detection rules matched this dataset.</td></tr>'
    event_rows = "".join(f"<tr><td>{_esc(e.get('timestamp'))}</td><td>{e.get('event_id')}</td><td>{_esc(e.get('username'))}</td><td>{_esc(e.get('source'))}</td><td>{_esc(e.get('logon_type'))}</td><td>{_esc(e.get('computer'))}</td></tr>" for e in events[:500])
    if not event_rows: event_rows = '<tr><td colspan="6">No events in dataset.</td></tr>'
    start, end = stats.get("period_start") or "Unknown", stats.get("period_end") or "Unknown"
    generated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    return f'''<!doctype html><html><head><meta charset="utf-8"><title>{TITLE}</title><style>body{{font:15px Arial,sans-serif;max-width:1100px;margin:40px auto;color:#182230}}h1{{color:#10365c}}table{{border-collapse:collapse;width:100%;margin-bottom:24px}}td,th{{padding:9px;border:1px solid #ccd5df;text-align:left}}th{{background:#eaf0f6}}.note{{padding:12px;background:#fff6df}}</style></head><body><h1>{TITLE}</h1><p>Generated {generated}. Analysis period: {_esc(start)} to {_esc(end)}.</p><p>Data source: {_esc(data_source)}</p><h2>Executive summary</h2><p>Analyzed {stats['total']} authentication events: {stats['success']} successful, {stats['failed']} failures, and {stats['lockouts']} lockouts. The configured rules produced {stats['alert_count']} review alert(s). Alerts are leads for investigation, not conclusions of malicious activity.</p><h2>Statistics</h2><ul><li>Successful logons (4624): {stats['success']}</li><li>Failed authentication (4625/4771/4776): {stats['failed']}</li><li>Account lockouts (4740): {stats['lockouts']}</li><li>Alerts: {stats['alert_count']}</li></ul><h2>Detection findings</h2><table><thead><tr><th>Time (UTC)</th><th>Severity</th><th>Rule</th><th>Account</th><th>Source</th><th>Review summary</th></tr></thead><tbody>{rows}</tbody></table><h2>Investigation timeline and event details</h2><p>Chronological normalized events (first 500 shown; download CSV for the complete set).</p><table><thead><tr><th>Time (UTC)</th><th>Event ID</th><th>Account</th><th>Source</th><th>Logon type</th><th>Computer</th></tr></thead><tbody>{event_rows}</tbody></table><h2>Recommendations</h2><ul><li>Validate the account owner, expected activity, and source endpoint with the system owner.</li><li>Correlate with endpoint, VPN, and identity provider telemetry; preserve original EVTX evidence.</li><li>Review lockout policy, service credentials, and stale sessions before concluding an attack.</li></ul><p class="note"><b>Limitations:</b> Event availability, audit policy, clock skew, field population, and collection scope affect conclusions. Network source fields may be blank or reported as '-' by Windows. Thresholds are configurable. This report does not infer intent or assert compromise.</p></body></html>'''
