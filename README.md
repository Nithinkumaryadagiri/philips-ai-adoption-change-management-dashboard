# AI Adoption and Change Management Measurement Dashboard

> Synthetic learning project built Dec 2026 for internship preparation. All data is synthetic and generated for demonstration; no employer or customer data is used.

Measures AI tool adoption, training completion and active use by team, flagging groups that need coaching, champions or workflow redesign rather than more licences.

## Architecture

```mermaid
flowchart LR
    Usage logs --> Training records --> Team aggregation --> Health score --> At risk flags --> Coaching plan
```

## What it demonstrates

- Clear input validation and documented scoring or routing rules
- Human review gates where automated decisions carry risk
- Auditable outputs with owners, reasons and measurable outcomes
- Standard library only Python, so the demo runs anywhere

## Run

```bash
python3 main.py
python3 -m unittest -q
```

## Limitations

Synthetic demo data only. Thresholds in `config.json` are illustrative and would be calibrated with stakeholders, real volumes and governance owners before any production use.
