"""Input selection helper shared by the dashboard and its tests."""
from app.event_parser import load_events


def load_dashboard_data(uploaded=None, use_sample=False):
    """Resolve an upload or the labelled training dataset for the dashboard."""
    if uploaded is not None:
        return load_events(uploaded), getattr(uploaded, "name", "uploaded file")
    if use_sample:
        return load_events("data/sample/auth_events.json"), "SIMULATED TRAINING DATA — data/sample/auth_events.json"
    return [], "No data selected"
