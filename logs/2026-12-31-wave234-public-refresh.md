# Wave234 public refresh

Checked Kaggle kernel states at 2026-12-31 21:57:54 UTC. Ghazaros public approach was COMPLETE (last run 21:25:53.710 UTC); its public `submission.csv` was downloaded to `work/wave234-public/ghazaros-best-public/`. Tony Meta-Port remained RUNNING (last run 19:05:20.160 UTC). Alex Rudolph was COMPLETE (last run 21:30:44.957 UTC); that same run was already fetched in Wave233, with no newer run listed.

The Ghazaros CSV SHA-256 is `52b3943bebbe0decba2f51f04463e9e142d06ae738de83c638ea9edab3a561fa`. Local replay passed all 1,000 rows at 123,519 instructions. `tools/harvest_audit.py` compared it with `work/wave228-goodpjw/merged.csv` (123,519): one unique candidate, zero invalid candidate rows, zero strict row updates. The rebuilt merge replay is valid at 123,519 and has the same SHA-256 as the frontier (`476e53917a8cf8b7a6f173b7bae40ed772b121da7762a05bfc773f1326c2d358`).

No 401/403 occurred. No submission was made and the baseline was not edited. Detailed evidence: `evals/wave234-public-refresh-audit.json`.
