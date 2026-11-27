# Testing and validation

## Automated tests

The unit suite covers labelled sample loading, dashboard input selection, event ID filtering, named Event XML field extraction, missing fields, UTC normalization, configurable threshold/window behavior, lockout alerting, statistics, and HTML/CSV report output. Run `python -m pytest`.

## Validation categories

- **Unit tests:** deterministic and based only on explicitly simulated sample records.
- **Simulated dashboard demonstration:** sample JSON is labelled simulated in the file and UI; it is not Windows evidence.
- **Actual VM validation:** not performed in this environment. VBoxManage VM enumeration returned `E_ACCESSDENIED`; reading the Security log was unauthorized. No actual VM names, event exports, or real findings are claimed.

The suite requires pytest from requirements.txt. Streamlit and python-evtx are needed for dashboard and EVTX input respectively. Environment inspection at build time found Python 3.12.10; packages were installed successfully after network access approval. Result: **9 passed**. Streamlit UI runtime/browser validation and actual EVTX fixture validation remain outstanding.
