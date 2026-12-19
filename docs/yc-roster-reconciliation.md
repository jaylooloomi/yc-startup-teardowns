# Offline YC roster reconciliation

The frozen catalogue, manually verified supplements, and reviewed manifests remain unchanged. Use **permitted** roster input or individually confirmed YC profiles. This command does not fetch or redistribute pages:

```sh
python tools/reconcile_yc_rosters.py --evidence data/catalog/coverage/2026-12-19-profile-evidence.json
python -m unittest discover -s tests -p 'test_reconcile_yc_rosters.py'
```

The JSON evidence format consists of `schema_version: 1`, optional manually verified direct slug `aliases`, and `batches` keyed by cohort. Each batch has an official `source_url`, an ISO `checked_on` date, and `sources` with `slug`, `company`, and the official profile `source_url`. Leave `complete` off or false for spot-checks. Mark it true only with an independently confirmed complete authorized roster and a matching `expected_count`. Verify aliases manually before use; do not infer identity from similar names.

`partial` means only supplied profiles were compared; `not_checked` means there was no supplied evidence. `enumerated` reflects supplied complete evidence, not independently confirmed availability by this offline tool. New entries are candidates for the verified supplement, never automatic writes. Moves/conflicts are separate; unseen entries are never removed. Year flags filter the report, not the cross-cohort identity check. Both `/companies` and `/companies/` are valid directory paths; individual profile URLs cannot establish complete-batch evidence. Do not publish raw exports or submitted material beyond allowed factual records.

The initial comparison covered 22 known snapshot cohorts as a scope inventory: 4 had partial evidence (6 already confirmed profile records), 18 had no new roster evidence, and 0 were fully reconciled. No new companies were added in this run.
