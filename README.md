<p align="center">
  <img src="assets/logo.png" alt="Cyber Legends official logo" width="220">
</p>

<h1 align="center">SOC Alert Triage Prioritizer</h1>

<p align="center">Rank SOC alerts into a P1-P4 work queue using severity, confidence, asset criticality and alert age.</p>

<p align="center"><strong>Cyber Legends, Lahore</strong> | Imagin The Possibility | <a href="https://cyberlegends.org">cyberlegends.org</a></p>

![Example output overview](assets/overview.svg)

## Why this exists

Analysts drown in unranked alert queues. This tool scores every alert the same way every time, so the queue order is defensible and ageing high severity alerts surface first.

## Features

- Transparent priority score: severity, confidence, asset criticality, age
- P1 to P4 bands with a recommended first action
- Queue sorted ready to work, oldest critical first on ties
- Counts per priority for shift handover
- Pure Python standard library, no network calls, no data leaves your machine
- Library API (`analyze`) plus a command line interface
- Bundled sample data and a runnable example

## Mapping

Aligned with MITRE ATT&CK informed triage and common SOC severity models; pairs with SIEM alert exports in JSON.

## Install

```bash
git clone <this-repository>
cd soc-alert-triage-prioritizer
pip install -e .
```

Python 3.9 or newer. No third party dependencies.

## Usage

```bash
PYTHONPATH=src python -m soc_alert_triage examples/sample.json
# or, after install:
soc-alert-triage-prioritizer examples/sample.json --output results.json
# or run the bundled example:
python examples/run_example.py
```

Library use:

```python
import json
from soc_alert_triage import analyze

data = json.load(open("examples/sample.json"))
print(analyze(data))
```

## Input format

`{"alerts": [{"id": "A-1", "title": "Ransomware behaviour", "severity": "critical", "confidence": 90, "asset_criticality": 5, "age_minutes": 45}]}`. Severity is critical/high/medium/low, confidence 0-100, criticality 1-5.

See `examples/sample.json` for a complete worked example.

## Output

JSON queue with priority, score, recommended action per alert, and priority counts.

## Tests

```bash
python -m unittest discover -s tests -v
# or, if pytest is installed:
python -m pytest
```

## Security

See [SECURITY.md](SECURITY.md). Report vulnerabilities privately to
info@cyberlegends.org.

## License

MIT. See [LICENSE](LICENSE).

## About Cyber Legends

Built by Cyber Legends, Lahore, a cybersecurity training, services and
solutions provider. Explore trainings and services at
[cyberlegends.org](https://cyberlegends.org). #CyberLegends
