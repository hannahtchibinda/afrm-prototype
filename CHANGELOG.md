# Changelog

## 1.1.0 - 2026-12-06

### Changed
- CR-001 (#3): the burn discrepancy flag is raised only after `discrepancy_persistence`
  (default 2) valid readings in a row at or above the discrepancy ratio. Fuel statuses are
  unchanged. Healthy flights wrongly flagged fell from 9.3% to 1.6-1.9%; fuel leaks flagged
  fell from 99.7-99.9% to 94.1-95.0% and are flagged about 30 minutes later.
- The evaluation script records the time to the first discrepancy flag and accepts `--out`.

### Added
- Documents missing from the baseline, found by configuration audit: `LICENSE`,
  `docs/criteria.md` and `docs/requirements.md`. The empty `docs/requirement.md` was removed.
- The package version now matches the release tag (it was still 0.1.0).

## 1.0.1 - 2026-12-06

### Security
- filelock 4.2.6 to 4.3.3 in `requirements-dev.lock` (#2). Advisories published on
  4 December 2026 made CI fail on baseline v1.0.0 (pip-audit).
- The v1.0.1 tag was first created on the wrong commit and was corrected.

## 1.0.0 - 2026-12-06
- Baseline: Assignment 1 AFRM prototype.
