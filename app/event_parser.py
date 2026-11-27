"""Import and normalize exported Windows authentication events."""
from __future__ import annotations

import csv
import io
import json
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .config import AUTH_EVENT_IDS

FIELDS = ("event_id", "timestamp", "username", "source", "logon_type", "computer", "message", "record_id")


def parse_timestamp(value: Any) -> str | None:
    if value in (None, ""):
        return None
    if isinstance(value, (int, float)):
        dt = datetime.fromtimestamp(value, timezone.utc)
    else:
        raw = str(value).strip().replace("Z", "+00:00")
        try:
            dt = datetime.fromisoformat(raw)
        except ValueError:
            for fmt in ("%m/%d/%Y %I:%M:%S %p", "%Y-%m-%d %H:%M:%S"):
                try:
                    dt = datetime.strptime(raw, fmt).replace(tzinfo=timezone.utc)
                    break
                except ValueError:
                    continue
            else:
                return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc).isoformat()


def _first(row: dict, *names):
    lowered = {str(k).lower().strip(): v for k, v in row.items()}
    for name in names:
        if lowered.get(name.lower()) not in (None, ""):
            return lowered[name.lower()]
    return None


def normalize_event(row: dict[str, Any]) -> dict[str, Any] | None:
    xml = _first(row, "xml", "event xml") or ""
    if xml:
        try:
            root = ET.fromstring(xml)
            ns = {"e": "http://schemas.microsoft.com/win/2004/08/events/event"}
            system = root.find("e:System", ns)
            event_data = root.find("e:EventData", ns)
            if system is not None:
                event_id_node = system.find("e:EventID", ns)
                row = {**row, "event_id": event_id_node.text if event_id_node is not None else None,
                       "timestamp": system.find("e:TimeCreated", ns).attrib.get("SystemTime") if system.find("e:TimeCreated", ns) is not None else None,
                       "computer": system.findtext("e:Computer", default="", namespaces=ns),
                       "record_id": system.findtext("e:EventRecordID", default="", namespaces=ns)}
            fields = {d.attrib.get("Name", ""): d.text or "" for d in event_data} if event_data is not None else {}
            row = {**row, **fields}
        except ET.ParseError:
            pass
    event_id = _first(row, "event_id", "eventid", "id", "event code")
    try:
        event_id = int(str(event_id).strip())
    except (TypeError, ValueError):
        return None
    if event_id not in AUTH_EVENT_IDS:
        return None
    username = _first(row, "username", "targetusername", "target user name", "account name", "subjectusername", "user")
    if not username:
        username = _first(row, "target_user_name", "target account")
    source = _first(row, "source", "ipaddress", "ip address", "workstationname", "workstation name", "source network address", "client address", "callercomputername")
    if source in ("-", "::1", "127.0.0.1"):
        source = "Unknown" if source == "-" else source
    logon_type = _first(row, "logon_type", "logon type", "logontype")
    stamp = parse_timestamp(_first(row, "timestamp", "timecreated", "time created", "date and time", "datetime"))
    try:
        logon_type = int(logon_type) if logon_type not in (None, "") else None
    except (ValueError, TypeError):
        pass
    return {"event_id": event_id, "timestamp": stamp, "username": str(username or "Unknown"),
            "source": str(source or "Unknown"), "logon_type": logon_type,
            "computer": str(_first(row, "computer", "computername", "host") or "Unknown"),
            "message": str(_first(row, "message", "description") or ""),
            "record_id": str(_first(row, "record_id", "eventrecordid") or "")}


def _read_evtx(path: Path) -> list[dict]:
    try:
        from Evtx.Evtx import Evtx
    except ImportError as exc:
        raise RuntimeError("EVTX support requires python-evtx. Install requirements.txt.") from exc
    events = []
    with Evtx(str(path)) as log:
        for record in log.records():
            try:
                events.append({"xml": record.xml()})
            except Exception:
                continue
    return events


def load_events(source: str | Path | Any) -> list[dict]:
    """Load CSV, JSON, JSONL, or EVTX path; file-like upload is also supported."""
    if hasattr(source, "read"):
        name = getattr(source, "name", "upload.json")
        raw = source.read()
        if isinstance(raw, bytes): raw = raw.decode("utf-8-sig", errors="replace")
        suffix = Path(name).suffix.lower()
        rows = _parse_text(raw, suffix)
    else:
        path = Path(source)
        if path.suffix.lower() == ".evtx":
            rows = _read_evtx(path)
        else:
            rows = _parse_text(path.read_text(encoding="utf-8-sig"), path.suffix.lower())
    normalized = [event for row in rows if (event := normalize_event(row))]
    return sorted(normalized, key=lambda e: e["timestamp"] or "")


def _parse_text(raw: str, suffix: str) -> list[dict]:
    if suffix == ".csv":
        return list(csv.DictReader(io.StringIO(raw)))
    if suffix in (".jsonl", ".ndjson"):
        return [json.loads(line) for line in raw.splitlines() if line.strip()]
    data = json.loads(raw)
    return data if isinstance(data, list) else data.get("events", [data])
