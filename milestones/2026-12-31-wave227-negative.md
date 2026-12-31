# Milestone — Wave227 negative constructive pilot

- **Frontier:** unchanged at 123,521.
- **Method:** shared binary basis with fixed-width chunks at widths 16, 20,
  and 24, tested on the 30 longest incumbent rows.
- **Result:** 90 candidates were exact-valid; all were larger than their
  incumbent rows. No strict updates; no full replay.
- **Decision:** stop this fixed-width recipe and test cross-target shared-value
  synthesis.
- **Evidence:** `evals/wave227-constructive-pilot.json` and
  `logs/2026-12-31-wave227.md`.
