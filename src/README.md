# Planned core modules (not implemented in Week 1)

- `ingest.py`: CSV/XLSX input normalization and original-row lineage.
- `validate.py`: required fields, duplicates, matched product/units, issue taxonomy.
- `reconcile.py`: exact-ID grouped receipt events; as-of snapshot; operational status.
- `metrics.py`: groupwise due-line fill, OTC and exception explanations.
- `exports.py`: consistent reconciliation and action queue download.

These are **design intentions**, not files claimed complete. Implement in the relevant later week using tests and changes documented in the decision log.
