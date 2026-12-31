# Multi-agent trading simulation

This Python project explores how heuristic agents, data providers and risk checks interact in a simulated trading system. The names “retail”, “institutional” and “expert” describe roles in the code. They do not establish how real investors behave.

[Core dependencies](requirements-core.txt) · [Tests](tests) · [Validation notes](AUDIT.md)

## Run the offline check

From the repository root, use a fresh Python environment. The recorded run used Python 3.12 on Linux.

```bash
python -m pip install -r requirements-core.txt
python -m pytest tests -q
```

## What was verified

The [October 2026 audit](AUDIT.md) records one passing offline regression test. It also documents two fixes to the order types imported by `main.py` and the way nested risk settings are read. The previous configuration lookup could silently ignore selected limits.

## Optional integrations

| Component | Dependency or limitation |
| --- | --- |
| Default A-share data provider in `config.yaml` | Requires `akshare` |
| Additional providers and broker adapters | See [requirements.txt](requirements.txt). Some require external services. |
| MetaTrader 5 | Windows only |

The offline check did not validate market downloads, broker integrations or live order execution. No live orders were placed during the audit. The project has no verified annual return target or demonstrated profitable configuration.
