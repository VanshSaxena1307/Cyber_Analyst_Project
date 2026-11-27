# Testing and validation

## Automated tests

The unit suite covers labelled sample loading, upload-ready simulated CSV loading, distinct normal/failure/lockout scenarios, dashboard input selection, event ID filtering, named Event XML field extraction, missing fields, UTC normalization, configurable threshold/window behavior, lockout alerting, statistics, and HTML/CSV report output. Run `python -m pytest`.

## Validation categories

- **Unit tests:** deterministic and based only on explicitly simulated sample records.
- **Simulated dashboard demonstration:** the three supplied CSV scenarios are labelled simulated. The user uploaded them and confirmed the upload workflow works. These files are not Windows evidence.
- **Actual VM validation:** SRV1 and the Windows client were inspected on isolated VirtualBox Internal Network `LabNet`. AD DS and DNS are installed and SRV1 is promoted to `hcllab.test`; the client is signed in locally but has not joined the domain. The server's Security log contains records, but a relevant event export has not yet been collected or analyzed. No real findings are claimed.

The suite requires pytest from requirements.txt. Streamlit and python-evtx are needed for dashboard and EVTX input respectively. Environment inspection found Python 3.12.10; packages were installed successfully after network access approval. Result: **11 passed**. Actual Windows event export analysis and screenshot evidence remain outstanding.
