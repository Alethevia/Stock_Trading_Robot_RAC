# Multi-agent trading simulation experiments

A collection of heuristic agent, data-provider, risk-control and simulated execution experiments. “Retail”, “institutional” and “expert” names identify software roles; they are not observations of real investors or evidence of expert-level intelligence. There is no verified 30% annual-return target or profitable configuration.

## Offline core

```bash
python -m pip install -r requirements-core.txt
python -m pytest tests -q
```

`config.yaml` defaults to an A-share provider; using it requires `akshare`. `requirements.txt` contains the broader optional integrations. MetaTrader5 is Windows-only. Market downloads and broker integrations need their external services and were not validated by the offline checks.

The audit fixes exported order types used by `main.py` and nested configuration lookups that silently ignored selected risk limits. Simulation checks do not establish live execution correctness. No live broker orders were submitted. See [AUDIT.md](AUDIT.md).
