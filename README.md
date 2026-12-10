# Procurement Contract Ceiling Balance Tracker

**GOVIND AI LABS — Govind Singh Kushwah**

Reconcile fictional contract ceiling, committed orders, releases and invoiced balances using exact integer cents.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Ordered events: commit creates one order, invoice consumes open order balance, release frees only uninvoiced commitment. Excess ceiling is reported, never authorizes spending. Single currency and synthetic amounts in cents. No legal advice.

## Research Context and Attribution

- [Janu-Chaudhary/chardi-contracts](https://github.com/Janu-Chaudhary/chardi-contracts) — register #131, reported license: not reported; research reference only.
- [d4d0h/tenderradar](https://github.com/d4d0h/tenderradar) — register #137, reported license: not reported; research reference only.

Independently written with AI assistance. No upstream source, assets, models or datasets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

See TEST_REPORT.txt. Remote GitHub CI not verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
