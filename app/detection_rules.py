"""Transparent detections over normalized Windows authentication events."""
from collections import Counter, defaultdict
from datetime import datetime, timedelta


def detect(events: list[dict], failure_threshold: int = 5, window_minutes: int = 10) -> list[dict]:
    alerts = []
    failures = [e for e in events if e.get("event_id") in (4625, 4771, 4776) and e.get("timestamp")]
    groups = defaultdict(list)
    for event in failures:
        groups[event.get("username") or "Unknown"].append(event)
    for username, group in groups.items():
        group.sort(key=lambda e: e["timestamp"])
        left = 0
        for right, event in enumerate(group):
            end = datetime.fromisoformat(event["timestamp"])
            while left <= right and end - datetime.fromisoformat(group[left]["timestamp"]) > timedelta(minutes=window_minutes):
                left += 1
            burst = group[left:right + 1]
            if len(burst) == failure_threshold:
                count = sum(1 for x in group if end - timedelta(minutes=window_minutes) <= datetime.fromisoformat(x["timestamp"]) <= end)
                sources = sorted({x.get("source", "Unknown") for x in burst})
                alerts.append({"timestamp": event["timestamp"], "severity": "High" if count >= 10 else "Medium",
                    "rule": "Repeated authentication failures", "username": username, "count": count,
                    "source": ", ".join(sources), "event_ids": sorted({x["event_id"] for x in burst}),
                    "summary": f"{count} authentication failures for {username} within {window_minutes} minutes. Review context; this may have benign causes."})
    for event in events:
        if event.get("event_id") == 4740:
            alerts.append({"timestamp": event.get("timestamp"), "severity": "Medium", "rule": "Account lockout",
                "username": event.get("username", "Unknown"), "count": 1, "source": event.get("source", "Unknown"),
                "event_ids": [4740], "summary": f"Account lockout recorded for {event.get('username', 'Unknown')}. Check the caller computer and preceding failures."})
    return sorted(alerts, key=lambda a: a.get("timestamp") or "")


def statistics(events: list[dict], alerts: list[dict]) -> dict:
    count = Counter(e["event_id"] for e in events)
    accounts = Counter(e.get("username", "Unknown") for e in events)
    sources = Counter(e.get("source", "Unknown") for e in events if e.get("source") != "Unknown")
    stamps = [e["timestamp"] for e in events if e.get("timestamp")]
    return {"total": len(events), "success": count[4624], "failed": sum(count[x] for x in (4625, 4771, 4776)),
            "lockouts": count[4740], "alert_count": len(alerts), "top_accounts": accounts.most_common(10),
            "top_sources": sources.most_common(10), "period_start": min(stamps) if stamps else None,
            "period_end": max(stamps) if stamps else None}
